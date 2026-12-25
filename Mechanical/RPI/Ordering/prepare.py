"""Make local quote files only. Run from the repository root with KiCad 10."""
import csv
from decimal import Decimal, ROUND_HALF_UP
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


# 2026-12-25 dimension-only PCBWay estimates and ECB reference conversion.
# See Cost-estimate.md for fabrication settings, plate model and limitations.
USD_PER_EUR = Decimal("1.0695")
PCB_LOT = 5
PCB_USD = {"RPI.PCB": Decimal("44.41"), "EFPC6.PCB": Decimal("5.00")}


def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def plate_saving():
    # The validated DXFs have identical cuts apart from two shorter outside edges.
    # Interpolate gross AlMg3 material and laser rates between 2 mm and 3 mm.
    width_change = Decimal("0.05050") - Decimal("0.04034")
    sheet = width_change * Decimal("0.12840") * (32 + 47) / 2
    laser = 2 * width_change * (Decimal("1.65") + Decimal("2.34")) / 2
    return money((sheet + laser) / Decimal("1.23"))


def estimate_board(row, ref):
    dollars = PCB_USD[ref]
    cost = money(dollars / USD_PER_EUR / PCB_LOT)
    row["Unit EUR net"] = row["Line EUR net"] = str(cost)
    row["Basis"] = "Calculator"
    check = "Verify PS1 drill fit." if ref == "RPI.PCB" else "Verify both plated SW1 slots."
    row["Notes"] = (f"One of {PCB_LOT}. PCBWay USD {dollars} per lot, 2026-12-25. "
                    f"Dimensions only. {check} See Cost-estimate.md for full lot costs and review limits.")


def shopping(pattern=None, compact=False):
    build = f"Pi5-C6-RPIF-{pattern}.csv" if pattern else "Pi5-C6.csv"
    if compact:
        build = f"Pi5-C6-RPI8-{pattern}.csv"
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
                    if pattern:
                        estimate_board(r, ref)

                if pattern and ref == "EFP Faceplate":
                    r["Notes"] = "10 HP display plate. Confirm separate pricing if ordered alone. Deburr both sides."
                if ref in ("EFP Faceplate", "RPI Faceplate", "RPI finish", "EFP Legend"):
                    r["Supplier"] = "AMT"
                    r["Source URL"] = "https://amt-gmbh-metal.de/laserschneiden/"
                    r["Notes"] += " Confirm stock and finish. One combined inquiry for both plates."
                if ref == "RPI.C3":
                    r["Notes"] += " NRND. Keep D6 suffix."
                if ref == "EFPC6.PL1":
                    r["Notes"] = "EFP-C6 header mounts on rear."
                if compact and assy == "RPI":
                    for field in ("Reference", "Assembly", "Group", "Part or drawing"):
                        r[field] = r[field].replace("RPIF", "RPI8")
                    if ref == "RPI.U1 socket":
                        r["Supplier"] = "Adafruit"
                        r["Part or drawing"] = "1992"
                        r["Description"] = "Tall 2x20 socket, 3 mm solder tails"
                        r["Unit EUR net"] = r["Line EUR net"] = "3.00"
                        r["Source URL"] = "https://www.adafruit.com/product/1992"
                        r["Basis"] = "Allowance"
                        r["Notes"] = "USD 2.95 listing. Measure mated height and qualify contact current before use."
                    elif ref == "RPI Faceplate":
                        r["Part or drawing"] = "RPI8-Panel.dxf"
                        cost = money(Decimal(r["Unit EUR net"]) - plate_saving())
                        r["Unit EUR net"] = r["Line EUR net"] = str(cost)
                        r["Basis"] = "Allowance"
                        r["Notes"] = ("8 HP, 40.34 x 128.40 mm. Estimated material and cut saving only. "
                                      "See Cost-estimate.md. Confirm stock, deburring and finish for both plates.")
                    elif ref == "RPI insert":
                        r["Part or drawing"] = "RPI8/Insert-Pi5.stl"
                    elif ref in ("Pi spacers in U1", "Pi bolt"):
                        r["Part or drawing"] = r["Part or drawing"].replace("11 mm", "19 mm").replace("x 18", "x 25")
                        r["Notes"] = "Provisional dimensions. Match measured J8 stack. Requote length."
                    elif ref == "RPI.PCB":
                        r["Notes"] += " Rectangular 160 x 100 mm with eight round NPTH. Requote."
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
        total = sum(Decimal(r["Line EUR net"]) for r in rows.values())
        print(filename, len(rows), "lines, EUR", total)
        if pattern:
            pcbs = [r for r in rows.values() if r["Basis"] == "Calculator"]
            if len(pcbs) != len(PCB_USD) or any(r["Qty"] != "1" for r in pcbs):
                raise ValueError("Check host and display quantities before pricing PCB lots")
            allocated = sum(Decimal(r["Line EUR net"]) for r in pcbs)
            lots = money(sum(PCB_USD.values()) / USD_PER_EUR)
            print("One prototype buying both PCB lots, EUR", total - allocated + lots)


def pack(name, files):
    with ZipFile(HERE / (name + "-quote.zip"), "w") as archive:
        for path, data in sorted(files.items()):
            archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)


def panels(compact=False):
    files = {"Anfrage.txt": (HERE / "Anfrage.txt").read_bytes()}
    for part in ("RPI-Panel.dxf", "EFP-Panel.dxf", "EFP-Marking-only.dxf"):
        validate_dxf(part)
        folder = "MARK_ONLY/" if "Marking" in part else "CUT/"
        files[folder + part] = (CAD / part).read_bytes()
    if compact:
        from compact import SLOTS, WIDTH
        validate_dxf("RPI8/RPI8-Panel.dxf", WIDTH, SLOTS)
        del files["CUT/RPI-Panel.dxf"]
        files["CUT/RPI8-Panel.dxf"] = (CAD / "RPI8/RPI8-Panel.dxf").read_bytes()
        note = files["Anfrage.txt"].decode("utf8").replace("je 10 TE", "8 TE und 10 TE")
        note = note.replace("RPI", "RPI8").replace("Fertigmaß je Platte", "Fertigmaß RPI8 40,34 × 128,40 mm und EFP")
        files["Anfrage.txt"] = note.encode("utf8")
    pack("Panels-RPI8" if compact else "Panels", files)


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
    host = name in ("RPI", "RPIF", "RPI8")
    arcs = 0 if name == "RPI8" else 16 if host else 8
    if size != (160000000 if host else 43180000, 100000000) or profile.count(b"G02*") != arcs:
        raise ValueError(f"{name} check outline or internal cutouts")
    pth = files[name + "-PTH.drl"].decode("ascii").splitlines()
    npth = files[name + "-NPTH.drl"].decode("ascii").splitlines()
    if sum(line.startswith("X") for line in npth) != (8 if name == "RPI8" else 4 if name == "EFP-C6" else 0):
        raise ValueError(f"{name} check NPTH pattern")
    if name == "RPI8":
        # KiCad may lift the pen between any two edges.
        edges = set()
        last = None
        for x, y, op in re.findall(rb"^X(\d+)Y(-?\d+)D0([12])", profile, re.MULTILINE):
            if op == b"1":
                edges.add(frozenset((last, (x, y))))
            last = (x, y)
        if (len(edges) != 4 or len(set(xy)) != 4 or profile.count(b"D01*") != 4
                or any(len(e) != 2 or all(len(set(axis)) > 1 for axis in zip(*e)) for e in edges)
                or any(sum(point in e for e in edges) != 2 for point in xy)):
            raise ValueError("Check rectangular RPI8 perimeter")
        if any("M15" in line or "G85" in line for line in pth + npth):
            raise ValueError("Unexpected routed slots")
        for drill in ("2.500", "2.700"):
            tool = next(line.split("C")[0] for line in npth if line.endswith("C" + drill))
            hits = npth[npth.index(tool)+1:]
            if sum(line.startswith("X") for line in hits[:4]) != 4:
                raise ValueError("Check RPI8 mounting holes")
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
        shopping(pattern, compact=True)
    panels()
    panels(compact=True)
    for design in ("RPI", "RPIF", "RPI8", "EFP-C6", "EFP"):
        board(design)
