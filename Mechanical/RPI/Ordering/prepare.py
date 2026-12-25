"""Make local quote files only. Run from the repository root with KiCad 10."""
import csv
from decimal import Decimal
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
CAD = HERE.parent
sys.path.insert(0, str(CAD))
from build import CLI, validate_dxf


RPIF = {
    "R": ("RACM30-05SK/277", "RS Austria", "https://at.rs-online.com/web/p/acdc-wandler/2745363", "17.71"),
    "M": ("IRM-30-5", "DigiKey DE", "https://www.digikey.de/en/products/detail/mean-well-usa-inc/IRM-30-5/7704672", "11.33"),
}


def shopping(pattern=None):
    build = f"Pi5-C6-RPIF-{pattern}.csv" if pattern else "Pi5-C6.csv"
    orders = {build: {}}
    if not pattern:
        orders["Optional-rack.csv"] = {}
    for source in ("BOM.csv", "BOM-EFP-C6.csv"):
        with (CAD / source).open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                assy, ref = r["Assembly"], r["Reference"]
                if assy == "EFP" or r["Basis"] == "Included":
                    continue
                if pattern and assy == "3U rack":
                    continue
                rows = orders["Optional-rack.csv" if assy == "3U rack" else build]
                if pattern and assy == "RPI":
                    if ref in ("RPI.C1", "RPI.L1", "RPI.R1,RPI.R2"):
                        continue
                    r["Assembly"] = "RPIF"
                    r["Reference"] = ref.replace("RPI.", "RPIF.")
                    if r["Group"] == "RPI":
                        r["Group"] = "RPIF"
                    if ref == "RPI.PCB":
                        r["Part or drawing"] = "RPIF.kicad_pcb"
                    if ref == "RPI.PS1":
                        part, r["Supplier"], r["Source URL"], cost = RPIF[pattern]
                        r["Part or drawing"] = r["Description"] = part
                        r["Unit EUR net"] = r["Line EUR net"] = cost
                        r["Basis"] = "Listing"
                        r["Notes"] = f"Prototype only. Fit one supply in the {pattern} holes. Verify before ordering."
                if ref.endswith(".PCB"):
                    r["Supplier"] = "PCBWay"
                    r["Source URL"] = "https://www.pcbway.com/QuickOrderOnline.aspx"
                    r["Notes"] += " " + ("Verify PS1 drill fit." if assy == "RPI"
                                         else "Confirm both short plated slots at SW1.")
                if ref in ("EFP Faceplate", "RPI Faceplate", "RPI finish", "EFP Legend"):
                    r["Supplier"] = "AMT"
                    r["Source URL"] = "https://amt-gmbh-metal.de/laserschneiden/"
                    r["Notes"] += " Confirm stock and finish. One combined inquiry for both plates."
                if ref == "RPI.C3":
                    r["Notes"] += " NRND. Keep D6 suffix."
                if ref == "EFPC6.PL1":
                    r["Notes"] = "EFP-C6 header mounts on rear."
                # Keep the low-profile insert nuts separate from the Pi hardware.
                key = (r["Supplier"], r["Part or drawing"], r["Unit"], r["Unit EUR net"],
                       r["Basis"], ref == "Pi nut")
                qty = int(r["Qty"])
                if Decimal(r["Line EUR net"]) != qty * Decimal(r["Unit EUR net"]):
                    raise ValueError(ref)
                if key not in rows:
                    rows[key] = r
                    continue
                item = rows[key]
                item["Qty"] = str(int(item["Qty"]) + qty)
                item["Line EUR net"] = str(Decimal(item["Line EUR net"]) + Decimal(r["Line EUR net"]))
                for field in ("Assembly", "Group", "Reference", "Notes"):
                    if r[field] not in item[field].split(" / "):
                        item[field] += " / " + r[field]

    for filename, rows in orders.items():
        fields = ["Supplier", "Part or drawing", "Qty", "Unit", "Description", "Unit EUR net",
                  "Line EUR net", "Basis", "Source URL", "Assembly", "Reference", "Group", "Notes"]
        with (HERE / filename).open("w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows[k] for k in sorted(rows))
        print(filename, len(rows), "lines, EUR", sum(Decimal(r["Line EUR net"]) for r in rows.values()))


def pack(name, files):
    with ZipFile(HERE / (name + "-quote.zip"), "w") as archive:
        for path, data in sorted(files.items()):
            archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)


def panels():
    files = {"Anfrage.txt": (HERE / "Anfrage.txt").read_bytes()}
    for part in ("RPI-Panel.dxf", "EFP-Panel.dxf", "EFP-Marking-only.dxf"):
        validate_dxf(part)
        folder = "MARK_ONLY/" if "Marking" in part else "CUT/"
        files[folder + part] = (CAD / part).read_bytes()
    pack("Panels", files)


def board(name):
    pcb = Path("KiCad") / name / (name + ".kicad_pcb")
    with tempfile.TemporaryDirectory() as tmp:
        def run(*args):
            subprocess.run([CLI, "pcb", "export", *args, "-o", tmp + "/", pcb], check=True)

        run("gerbers", "--layers", "F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts",
            "--check-zones", "--no-x2", "--no-netlist", "--subtract-soldermask")
        run("drill", "--excellon-separate-th", "--excellon-oval-format", "route")
        files = {f.name: f.read_bytes() for f in Path(tmp).iterdir() if f.suffix != ".gbrjob"}

    if sorted(Path(k).suffix for k in files) != [
        ".drl", ".drl", ".gbl", ".gbo", ".gbs", ".gm1", ".gtl", ".gto", ".gts"
    ]:
        raise ValueError(f"{name} incomplete layer set")
    for path, data in files.items():
        if not data.rstrip().endswith(b"M30" if path.endswith(".drl") else b"M02*"):
            raise ValueError(path)
    profile = files[name + "-Edge_Cuts.gm1"]
    xy = re.findall(rb"^X(\d+)Y(-?\d+)", profile, re.MULTILINE)
    size = tuple(max(map(int, axis)) - min(map(int, axis)) for axis in zip(*xy))
    host = name in ("RPI", "RPIF")
    if size != (160000000 if host else 43180000, 100000000) or profile.count(b"G02*") != (16 if host else 8):
        raise ValueError(f"{name} check outline or internal cutouts")
    pth = files[name + "-PTH.drl"].decode("ascii").splitlines()
    npth = files[name + "-NPTH.drl"].decode("ascii").splitlines()
    if sum(line.startswith("X") for line in npth) != (4 if name == "EFP-C6" else 0):
        raise ValueError(f"{name} check NPTH pattern")
    if not host:
        tool = next(line.split("C")[0] for line in pth if line.endswith("C1.500"))
        routes = [f"G00X70.94Y{y}\nM15\nG01X72.24Y{y}\nM16" for y in ("-121.9", "-133.1")]
        if pth.count("M15") != 2 or not all(route in "\n".join(pth[pth.index(tool):]) for route in routes):
            raise ValueError(f"{name} check encoder slot plating, position and length")
    pack(name, files)


if __name__ == "__main__":
    shopping()
    for pattern in RPIF:
        shopping(pattern)
    panels()
    for design in ("RPI", "RPIF", "EFP-C6", "EFP"):
        board(design)
