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


SUPPLIES = {
    "R": ("RACM30-05SK/277", "RS Austria", "https://at.rs-online.com/web/p/acdc-wandler/2745363", "17.71"),
    "M": ("IRM-30-5", "DigiKey DE", "https://www.digikey.de/en/products/detail/mean-well-usa-inc/IRM-30-5/7704672", "11.33"),
}


# 2026-12-25 dimension-only PCBWay estimates and ECB reference conversion.
# See Cost-estimate.md for fabrication settings, plate model and limitations.
USD_PER_EUR = Decimal("1.0695")
PCB_LOT = 5
PCB_USD = {"RPI8.PCB": Decimal("44.41"), "EFPC6.PCB": Decimal("5.00")}


def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def estimate_board(row, ref):
    dollars = PCB_USD[ref]
    cost = money(dollars / USD_PER_EUR / PCB_LOT)
    row["Unit EUR net"] = row["Line EUR net"] = str(cost)
    row["Basis"] = "Calculator"
    check = "Verify PS1 drill fit." if ref == "RPI8.PCB" else "Verify both plated SW1 slots."
    row["Notes"] = (f"One of {PCB_LOT}. PCBWay USD {dollars} per lot, 2026-12-25. "
                    f"Dimensions only. {check} See Cost-estimate.md for full lot costs and review limits.")


def shopping(pattern):
    build = f"Pi5-C6-RPI8-{pattern}.csv"
    orders = {build: {}}
    if pattern == "R":
        orders["Optional-rack.csv"] = {}
    for source in ("BOM.csv", "BOM-EFP-C6.csv"):
        with (CAD / source).open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                assy, ref = r["Assembly"], r["Reference"]
                if assy == "EFP" or r["Basis"] == "Included":
                    continue
                if pattern != "R" and assy == "3U rack":
                    continue
                rows = orders["Optional-rack.csv" if assy == "3U rack" else build]
                if ref == "RPI8.PS1":
                    part, r["Supplier"], r["Source URL"], cost = SUPPLIES[pattern]
                    r["Part or drawing"] = r["Description"] = part
                    r["Unit EUR net"] = r["Line EUR net"] = cost
                    r["Notes"] = f"Prototype only. Fit one supply in the {pattern} holes."
                if ref.endswith(".PCB"):
                    r["Supplier"] = "PCBWay"
                    r["Source URL"] = "https://www.pcbway.com/QuickOrderOnline.aspx"
                    estimate_board(r, ref)
                if ref in ("EFP Faceplate", "RPI8 Faceplate", "RPI8 finish", "EFP Legend"):
                    r["Supplier"] = "AMT"
                    r["Source URL"] = "https://amt-gmbh-metal.de/laserschneiden/"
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
        total = sum(Decimal(r["Line EUR net"]) for r in rows.values())
        print(filename, len(rows), "lines, EUR", total)
        if filename == build:
            pcbs = [r for r in rows.values() if r["Basis"] == "Calculator"]
            if len(pcbs) != len(PCB_USD) or any(r["Qty"] != "1" for r in pcbs):
                raise ValueError("Check host and display quantities before pricing PCB lots")
            allocated = sum(Decimal(r["Line EUR net"]) for r in pcbs)
            lots = money(sum(PCB_USD.values()) / USD_PER_EUR)
            print("One prototype buying both PCB lots, EUR", total - allocated + lots)


def five_hosts(pattern):
    """Five complete carriers without the Pi, rack, link or panel electronics."""
    with (CAD / "BOM.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f)
                if r["Assembly"] == "RPI8" and r["Reference"] != "RPI8.U1"]
    for row in rows:
        ref = row["Reference"]
        if ref == "RPI8.PS1":
            part, row["Supplier"], row["Source URL"], cost = SUPPLIES[pattern]
            row["Part or drawing"] = row["Description"] = part
            row["Unit EUR net"] = cost
            row["Notes"] = f"One per board in the {pattern} holes. Leave the other set empty."
        if ref == "RPI8.PCB":
            row["Unit EUR net"] = str(money(PCB_USD[ref] / USD_PER_EUR) / PCB_LOT)
            row["Notes"] = "One five-board PCBWay lot. Check bracket fit before release."
        if ref == "RPI8 finish":
            row["Notes"] = "Per plate. Request a combined price for five unmarked plates."
            row["Unit"] = "pc"
        if ref == "RPI8 insert":
            row["Notes"] = "Choose one matching insert per Pi. Five total."
        row["Qty"] = str(int(row["Qty"]) * PCB_LOT)
        row["Line EUR net"] = str(money(Decimal(row["Unit EUR net"]) * int(row["Qty"])))
    quantities = {r["Reference"]: int(r["Qty"]) for r in rows}
    assert quantities["RPI8.H7,RPI8.H8"] == 10
    assert all(quantities[k] == 5 for k in ("RPI8.PCB", "RPI8.PS1", "RPI8 Faceplate",
                                          "RPI8 finish", "RPI8 insert", "RPI8.U1 socket"))
    with (HERE / f"RPI8-5-{pattern}.csv").open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda r: (r["Supplier"], r["Reference"])))
    net = sum(Decimal(r["Line EUR net"]) for r in rows)
    dk = sum(Decimal(r["Line EUR net"]) for r in rows if r["Supplier"].startswith("DigiKey"))
    rs = sum(Decimal(r["Line EUR net"]) for r in rows if r["Supplier"].startswith("RS "))
    freight = (money(Decimal("8.15") / USD_PER_EUR) + Decimal("35.00")
               + (0 if dk >= 75 else 25)
               + Decimal("0" if rs >= 100 else "8.95" if rs >= 50 else "14.95"))
    vat = money((net + freight) * Decimal(".20"))
    total = net + freight + vat
    print("Five carriers", pattern, "parts", net, "freight", freight, "VAT", vat,
          "delivered", total, "each", money(total / PCB_LOT))


def pack(name, files):
    with ZipFile(HERE / (name + "-quote.zip"), "w") as archive:
        for path, data in sorted(files.items()):
            archive.writestr(ZipInfo(path), data, compress_type=ZIP_DEFLATED)


def panels():
    from compact import SLOTS, WIDTH
    files = {"Anfrage.txt": (HERE / "Anfrage.txt").read_bytes()}
    for part in ("EFP-Panel.dxf", "EFP-Marking-only.dxf"):
        validate_dxf(part)
        folder = "MARK_ONLY/" if "Marking" in part else "CUT/"
        files[folder + part] = (CAD / part).read_bytes()
    validate_dxf("RPI8/RPI8-Panel.dxf", WIDTH, SLOTS)
    files["CUT/RPI8-Panel.dxf"] = (CAD / "RPI8/RPI8-Panel.dxf").read_bytes()
    pack("Panels-RPI8", files)
    pack("RPI8-5-plates", {"Anfrage.txt": (HERE / "Anfrage-RPI8-5.txt").read_bytes(),
                           "RPI8-Panel.dxf": files["CUT/RPI8-Panel.dxf"]})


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
    host = name == "RPI8"
    arcs = 0 if host else 8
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
        for drill, count in (("2.500", 2), ("2.700", 4), ("2.800", 2)):
            tool = next(line.split("C")[0] for line in npth if line.endswith("C" + drill))
            hits = []
            for line in npth[npth.index(tool)+1:]:
                if not line.startswith("X"):
                    break
                hits.append(line)
            if len(hits) != count:
                raise ValueError(f"Check RPI8 {drill} mm mounting holes")
            if drill == "2.800" and set(hits) != {"X204.3Y-55.55", "X204.3Y-144.45"}:
                raise ValueError(f"Check SCHROFF hole locations {hits}")
    if not host:
        tool = next(line.split("C")[0] for line in pth if line.endswith("C1.500"))
        routes = [f"G00X70.94Y{y}\nM15\nG01X72.24Y{y}\nM16" for y in ("-121.9", "-133.1")]
        if pth.count("M15") != 2 or not all(route in "\n".join(pth[pth.index(tool):]) for route in routes):
            raise ValueError(f"{name} check encoder slot plating, position and length")
    pack(name, files)


if __name__ == "__main__":
    for pattern in SUPPLIES:
        shopping(pattern)
        five_hosts(pattern)
    panels()
    for design in ("RPI8", "EFP-C6", "EFP"):
        board(design)
