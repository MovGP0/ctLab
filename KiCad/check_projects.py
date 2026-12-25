"""Check project roots, portable library paths, and cable continuity with KiCad 10."""

import argparse
import csv
from functools import lru_cache
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parent


@lru_cache(maxsize=None)
def pad_numbers(module):
    source = module.read_text(encoding="utf-8")
    return set(re.findall(r'^\s*\(pad\s+"([^"]+)"', source, re.MULTILINE))


def check_footprints(cli, netlist, parts):
    """Match electrical pins to numbered pads, including the actual custom library."""
    exe = Path(shutil.which(str(cli)) or cli).resolve()
    stock = Path(os.environ.get("KICAD10_FOOTPRINT_DIR", exe.parent.parent / "share/kicad/footprints"))
    symbols = {(part.get("lib"), part.get("part")): {p.get("num") for p in part.findall("pins/pin")}
               for part in netlist.findall("./libparts/libpart")}
    mechanical = {"DIV.R38": {"S1", "S2"}, "IFP.RS1": {"SH"}, "PM8.SW4": {"MP"},
                  "EFP.SW1": {"MP"}, "EFPC6.SW1": {"MP"}}
    for component in parts:
        footprint = component.findtext("footprint")
        if not footprint:
            continue
        lib, name = footprint.split(":")
        if lib == "ctLab":
            base = ROOT / "libraries"
        elif stock.is_dir():
            base = stock
        else:
            continue
        source = component.find("libsource")
        pins = symbols[source.get("lib"), source.get("part")]
        pads = pad_numbers(base / (lib + ".pretty") / (name + ".kicad_mod"))
        ref = component.get("ref")
        assert pins <= pads, (ref, footprint, "missing pads", pins - pads)
        assert pads - pins == mechanical.get(ref, set()), (ref, footprint, "extra pads", pads - pins)


def check_population(cli, schematic, tmp, variant, overrides):
    """Compare KiCad's actual BOM exports, including the do-not-populate column."""
    def bom(assembly):
        output = tmp / f"{schematic.stem}-{assembly}.csv"
        args = ["--variant", assembly] if assembly else []
        subprocess.run([cli, "sch", "export", "bom", *args, "-o", output, schematic],
                       check=True, stdout=subprocess.DEVNULL)
        with output.open(encoding="utf-8-sig", newline="") as stream:
            return {row["Refs"]: (row["Value"], row["DNP"]) for row in csv.DictReader(stream)}

    expected = bom("")
    prefix = {"PS3-2": "PS3", "DCG-12": "DCG", "DCG-FIX": "DCGFIX"}.get(
        schematic.stem, schematic.stem)
    for ref, value in overrides.items():
        key = f"{prefix}.{ref}"
        old, dnp = expected[key]
        if value is None:
            expected[key] = (old, "DNP" if not dnp else "")
        else:
            assert not dnp and old != value, key
            expected[key] = (value, "")
    assert bom(variant) == expected, variant


def check_din(name, nets):
    """Physical DIN positions from card drawings, mounting holes and copper plots."""
    signals = {pin: signal for signal, pins in nets.items() for pin in pins}
    if name == "ctLab":
        for slot, card in enumerate(("IO8", "AD16", "DA12"), 1):
            for row in "ab":
                for n in range(1, 33):
                    pin = f"{row}{n}"
                    assert signals[f"ADAIO.CONN{slot}", pin] == signals[card + ".CONN1", pin]
        return
    prefix = {"AD16-8": "AD16", "DA12-8": "DA12", "IO8-32": "IO8",
              "FPGA": "FPGA", "ADA-IO": "ADAIO"}[name]

    def net(ref, pin):
        return signals[prefix + "." + ref, str(pin)]

    # Unlisted positions on the cards and ADA-IO must be individually open.
    expected = {1: "/V++", 2: "/AGnd", 3: "/AGnd", 4: "/V--", 23: "/DVcc",
                11: "/AGnd", 24: "/AGnd"}
    if name == "ADA-IO":
        expected.update({11: "/DGnd", 24: "/DGnd", 12: net("U1", 32)})
        expected.update({32-i: net("U1", 1+i) for i in range(8)})
        expected.update({20-i: net("U1", 40-i) for i in range(8)})
        expected.update({5+i: net("U1", 22+i) for i in range(6)})
    elif name == "IO8-32":
        # c’t 11/2007 p. 217 differs from the later PL3 ground bridge.
        assert net("PL3", 9) == "/DGnd" and net("PL3", 10) == "/DVcc"
        expected = {5: net("U1", 14), 6: net("U1", 15), 11: "/DGnd", 23: "/DVcc", 24: "/DGnd"}
        expected.update({20-i: net(f"C{3+i}", 1) for i in range(8)})
    elif name == "FPGA":
        expected.update({2: "/DGnd", 3: "/DGnd", 10: "/DGnd", 11: "/VccoF", 24: "/DGnd"})
    else:
        expected.update({7: net("U3", 1), 8: net("U3", 16), 9: net("U3", 15)})
        if name == "DA12-8":
            expected.update({10: net("U3", 2), 12: net("JP1", 1), 25: net("R10", 2),
                             29: net("U2", 3), 31: net("U2", 2), 32: net("U2", 1)})
        else:
            expected.update({12: net("JP2", 1), 25: net("R15", 2), 27: net("R16", 1),
                             28: net("R4", 1), 30: net("R3", 2), 32: net("R1", 1)})
    for slot in range(1, {"ADA-IO": 5, "FPGA": 3}.get(name, 1) + 1):
        for n in range(1, 33):
            if name == "FPGA" and n not in expected:
                continue  # U7 differential pair checks below
            target = None if name == "FPGA" and slot == 3 and n == 11 else expected.get(n)
            for row in "ab":
                actual = net(f"CONN{slot}", f"{row}{n}")
                if target is None:
                    assert actual.startswith("unconnected-") and len(nets[actual]) == 1, (name, slot, row, n)
                else:
                    assert actual == target, (name, slot, row, n, actual, target)


def check(project, cli, tmp):
    name = project.stem
    directory = project.parent
    schematic = project.with_suffix(".kicad_sch")
    config = json.loads(project.read_text(encoding="utf-8"))
    top, = config["schematic"]["top_level_sheets"]
    assert config["meta"]["filename"] == project.name, project
    assert top["filename"] == schematic.name, project
    if directory != ROOT:
        assert name == directory.name == name.upper(), project
        assert project.with_suffix(".kicad_pcb").exists(), project
    for kind, extension in [("sym", "kicad_sym"), ("fp", "pretty")]:
        table = (directory / (kind + "-lib-table")).read_text(encoding="utf-8")
        uri, = re.findall(r'\(uri "([^"]+)"\)', table)
        library = Path(uri.replace("${KIPRJMOD}", str(directory))).resolve()
        assert library == ROOT / "libraries" / ("ctLab." + extension), project
        assert library.exists(), library
    output = tmp / (name + ".xml")
    subprocess.run(
        [cli, "sch", "export", "netlist", "--format", "kicadxml", "-o", output, schematic],
        check=True,
    )
    netlist = ET.parse(output)
    sheets = netlist.findall("./design/sheet")
    assert sheets[0].get("name") == "/", project
    assert len(sheets) == len(config["sheets"]), project
    report = tmp / (name + ".json")
    subprocess.run(
        [cli, "sch", "erc", "--format", "json", "-o", report, schematic],
        check=True, stdout=subprocess.DEVNULL,
    )
    pages = json.loads(report.read_text(encoding="utf-8"))["sheets"]
    assert pages[0]["uuid_path"] == "/" + top["uuid"], project
    errors = [v for page in pages for v in page["violations"] if v["severity"] == "error"]
    parts = netlist.findall("./components/comp")
    if name != "ctLab":
        check_footprints(cli, netlist, parts)
    if name == "FPGA":
        oscillator = netlist.find("./components/comp[@ref='FPGA.U2']")
        assert oscillator.find("property[@name='dnp']") is not None
        check_population(cli, schematic, tmp, "DualClock", {"U2": None})
    missing = [c.get("ref") for c in parts if not c.findtext("datasheet", "").startswith("http")
               or not c.findtext("footprint")]
    for component in parts:
        if name != "ctLab":
            for code in ("DIN 40719-2", "EN IEC 81346-2:2019"):
                assert component.findtext(f"fields/field[@name='{code}']"), (project, component.get("ref"), code)
        if component.find("libsource").get("part") == "LF411":
            assert component.findtext("footprint") == "Package_DIP:DIP-8_W7.62mm"
    nets = {n.get("name"): {(p.get("ref"), p.get("pin")) for p in n}
            for n in netlist.findall("./nets/net")}
    if name in ("ctLab", "ADA-IO", "IO8-32", "AD16-8", "DA12-8", "FPGA"):
        check_din(name, nets)
    if name == "ctLab":
        assert nets and all(len(pins) == 2 for pins in nets.values())
        assert nets["/DIV.PL7:Pin1"] == {("DIV.PL7", "1"), ("TRMSC.PL2", "2")}
    if name in ("RPI8", "EFP"):
        signals = {pin: signal for signal, pins in nets.items() for pin in pins}

        def line(ref, pin):
            return signals[(name + "." + ref, str(pin))]

        assert len({line("PL1", p) for p in range(1, 5)}) == 4
        assert line("PL1", 2) == "/DGnd"
        if name == "RPI8":
            assert line("PS1", "R5") == line("PS1", "M4") == line("U1", 2) == line("U1", 4) == "/DVcc"
            assert all(line("U1", p) == line("PS1", "R4") == line("PS1", "M3") == "/DGnd"
                       for p in (6, 9, 14, 20, 25, 30, 34, 39))
            assert line("PL3", 1) == line("FS1", 1)
            assert line("FS1", 2) == line("RT1", 1)
            assert line("RT1", 2) == line("RV1", 1) == line("PS1", "R2") == line("PS1", "M1")
            assert line("PL3", 2) == line("RV1", 2) == line("PS1", "R1") == line("PS1", "M2")
            assert line("RT1", 2) != line("PL3", 2)
            assert line("U1", 8) == line("U2", 2) and line("U2", 4) == line("R4", 1)
            assert line("U1", 10) == line("U3", 6) == line("R6", 1)
            assert line("U1", 1) == line("U2", 5) == line("R6", 2) == "/3V3"
            for pin, net in [(1, line("R4", 2)), (3, "/DVcc"),
                             (7, line("U3", 3)), (9, line("R5", 1))]:
                assert line("PL2", pin) == line("PL2", pin + 1) == net
            assert line("U3", 2) == line("R5", 2)
            assert all(line("PL2", pin).startswith("unconnected-") for pin in (5, 6))
            assert line("PL1", 1) == line("FS2", 2) and line("FS2", 1) == "/DVcc"
            for pin, resistor, gpio in [(3, "R7", 7), (4, "R8", 29)]:
                assert line("PL1", pin) == line(resistor, 2)
                assert line(resistor, 1) == line("U1", gpio)
        else:
            assert line("D1", 2) == line("PL1", 1)
            assert line("D1", 1) == line("U1", 19)
            assert line("PL1", 3) == line("U1", 14)
            assert line("PL1", 4) == line("U1", 15)
            for i, contact in enumerate(("A", "B", "S1")):
                assert line("SW1", contact) == line("U1", 24-i) == line(f"R{i+1}", 2)
    if name in ("IFP", "PS3-2"):
        prefix = name.split("-")[0]
        signals = {pin: signal for signal, pins in nets.items() for pin in pins}

        def rail(ref, pin):
            return signals[(prefix + "." + ref, str(pin))]

        outputs = [("PL1", "U1", "U2", "U3")]
        if name == "PS3-2":
            outputs = [("PL1", "U6", "U5", "U4"), ("PL2", "U2", "U1", "U3")]
            omitted = {p.get("ref") for p in parts if p.find("property[@name='dnp']") is not None}
            assert omitted == {"PS3.TR2", "PS3.TR3", "PS3.TR6"}, omitted
            check_population(cli, schematic, tmp, "EI38", dict.fromkeys(f"TR{i}" for i in range(1, 7)))
        else:
            assert rail("PL2", 3) == rail("PL2", 4) == rail("U4", 3) == rail("U6", 8)
            assert rail("U6", 6) == rail("U5", 5) == rail("U9", 10) == rail("U10", 5)
            assert rail("U6", 5) not in {rail("PL1", 3), rail("PL1", 7)}
        seen = set()
        for header, pos, neg, digital in outputs:
            rails = [rail(digital, 1), rail(digital, 2), rail(pos, 3), rail(pos, 2),
                     rail(neg, 3), rail(digital, 2), rail(digital, 3)]
            assert len(set(rails)) == 6 and seen.isdisjoint(rails), header
            seen.update(rails)
            assert rail(neg, 1) == rail(pos, 2)
            for pin in range(1, 15):
                assert rail(header, pin) == rails[(pin - 1) // 2], (header, pin)
    if name == "DDS":
        check_population(cli, schematic, tmp, "50R", dict(
            R45="100R", R47="100R", R49="1k8", R50="150R", R51="100R", R52="100R"))
    if name == "TRMSC":
        check_population(cli, schematic, tmp, "DIV", dict(
            R3="27k", R7="10k", R8="82k", R10="8k2", R11="1k", R20="27k",
            JP2="Full gain - fit shunt", PL3=None, PL4=None, PL5=None))
    if name in ("ACV", "ACV-MANUAL"):
        manual = name == "ACV-MANUAL"
        refs = {c.get("ref"): c.findtext("value") for c in parts}
        assert all(r.startswith("ACV.") for r in refs)
        assert not any(c.find("property[@name='dnp']") is not None for c in parts)
        for ref in ("C19", "C21"):
            assert refs["ACV." + ref] == ("100µ 25V" if manual else "1000µ 25V")
        signals = {pin: signal for signal, pins in nets.items() for pin in pins}

        def net(ref, pin):
            return signals[("ACV." + ref, str(pin))]

        bits = [net("U5", 1), net("U5", 16), net("U7", 6), net("R19", 1)]
        assert net("U9", 6) == bits[2]
        if manual:
            assert net("S1", 13) == net("PL8", 1) == net("PL2", 2)
            for pos, code in enumerate([8, 9, 0, 1, 4, 5, 6, 7], 1):
                contact = net("S1", pos)
                active = {contact}
                for d in range(1, 11):
                    if net(f"D{d}", 2) == contact:
                        active.add(net(f"D{d}", 1))
                assert sum(1 << i for i, bit in enumerate(bits) if bit in active) == code, pos
        else:
            assert net("U3", 2) == net("C17", 2)
            assert net("U4", 2) == net("C14", 2)
            for i, bit in enumerate(bits):
                assert net(f"D{14-i}", 1) == bit
                assert net(f"D{14-i}", 2) == net("U2", 14 + i)
    if name == "DCG-FIX":
        check_population(cli, schematic, tmp, "Feb2008", dict(R1="4k7", R5="1k"))
        signals = {pin: signal for signal, pins in nets.items() for pin in pins}

        def contact(ref, pin):
            return signals[("DCGFIX." + ref, str(pin))]

        assert len(parts) == 14
        for i in (1, 4, 5, 7):
            assert contact("PL10", i) == contact("U10", i)
        assert contact("PL10", 2) == contact("U10", 3)
        assert contact("PL10", 3) == contact("R1", 1)
        assert contact("R1", 2) == contact("U10", 2) == contact("D2", 2)
        assert contact("U10", 6) == contact("D1", 2) == contact("Q2", 3)
        assert contact("Q1", 1) == contact("PL13", 5)
        assert contact("Q1", 3) == contact("PL13", 4)
        assert contact("PL1", 1) == contact("R3", 1)
        assert contact("R3", 2) == contact("D1", 1)
        assert contact("D2", 1) == contact("Q2", 2)
        assert contact("Q2", 1) == contact("R2", 2) == contact("R4", 2)
        assert contact("Q1", 2) == contact("R2", 1)
        assert contact("R4", 1) == contact("PL10", 7)
        assert contact("R5", 1) == contact("U10", 6)
        assert contact("R5", 2) == contact("C1", 1)
        assert contact("C1", 2) == contact("U10", 2)
        for ref, pins in (("PL10", (6, 8)), ("PL13", (1, 2, 3, 6))):
            for pin in pins:
                assert contact(ref, pin).startswith("unconnected-")
    if name in ("JTAG", "DCP", "FPGA"):
        signals = {pin: signal for signal, pins in nets.items() for pin in pins}

        def line(ref, pin):
            return signals[(name + "." + ref, str(pin))]

        if name == "DCP":
            assert len(parts) == 52
            assert line("PL2", 3) == line("FS1", 1)
            assert line("PL3", 2) == line("FS1", 2) == line("TR1", 5) == line("TR2", 5)
            assert line("PL2", 2) == line("PL3", 1) == line("TR1", 1) == line("TR2", 1)
            assert line("TR1", 6) == line("TR1", 9) == line("RB2", 4)
            assert line("TR1", 7) == line("TR1", 10) == line("RB2", 2)
            assert line("TR2", 7) == line("TR2", 9) == line("PL1", 7)
            assert line("PL1", 5) == line("U1", 3)
            assert line("PL1", 9) == line("U2", 3)
            assert line("PL1", 13) == line("U3", 3) == line("U4", 8)
            assert line("PL4", 1) == line("SW1", 14)
            assert line("PL4", 2) == line("SW2", 14)
            assert line("SW1", 11) == line("SW2", 11) == line("FS2", 1)
            assert line("RB3", 2) == line("FS2", 2)
            assert line("RB3", 3) == line("PL4", 3)
            assert line("PL6", 1) == line("Q12", 2) == line("RB3", 1) == line("PL7", 1)
            assert line("PL6", 2) == line("Q12", 1)
            assert line("PL6", 3) == line("Q12", 3)
            assert line("PL6", 4) == line("RB3", 4) == line("PL7", 2)
            assert len({line("PL6", i) for i in range(1, 9)}) == 8
            assert len({line("PL2", 1), line("PL1", 3), line("PL1", 7), line("PL6", 4)}) == 4
        else:
            header = "PL7" if name == "FPGA" else "PL9"
            assert len({line(header, i) for i in (1, 2, 4, 6, 8, 10)}) == 6
            assert all(line(header, i) == line(header, 1) for i in range(3, 14, 2))
        if name == "JTAG":
            assert len(parts) == 24
            for pc, rin, a, y, rout, target in [
                (4, 56, 9, 8, 51, 4), (3, 55, 5, 6, 57, 6), (2, 53, 2, 3, 58, 10)
            ]:
                assert line("CONN5", pc) == line(f"R{rin}", 1)
                assert line(f"R{rin}", 2) == line("U8", a)
                assert line("U8", y) == line(f"R{rout}", 1)
                assert line(f"R{rout}", 2) == line("PL9", target)
            assert line("U8", 1) == line("U8", 4) == line("U8", 10) == line("R60", 2)
            assert line("PL9", 8) == line("R62", 2)
            assert line("R62", 1) == line("U9", 2) == line("U8", 11) == line("R63", 2)
            assert line("U9", 3) == line("R64", 1)
            assert line("R64", 2) == line("CONN5", 13)
            assert line("PL9", 2) == line("JP6", 2) == line("D3", 2)
            assert line("PL10", 1) == line("JP6", 1) == line("U8", 14) == line("U9", 14)
            assert line("PL9", 2) != line("PL10", 1)
        if name == "FPGA":
            assert len(parts) == 99
            # Heise FPGA-Pinbelegung.pdf, b then a on each populated pair.
            rows = [*range(32, 24, -1), *range(22, 11, -1), *range(9, 4, -1)]
            positive = [20, 17, 14, 12, 10, 7, 5, 140, 131, 129, 127, 124,
                        122, 118, 112, 107, 104, 102, 99, 97, 95, 92, 89, 86]
            for row, pin in zip(rows, positive, strict=True):
                for conn in ("CONN1", "CONN2"):
                    assert line(conn, f"b{row}") == line("U7", pin)
                    assert line(conn, f"a{row}") == line("U7", pin + 1)
                assert line("CONN3", f"a{row}") == line("U7", pin + 1)
                assert line("CONN3", f"b{row}") == line("U7", pin + 1)
            for pin, r, target in [(111, 28, 4), (110, 27, 6), (109, 26, 8), (144, 29, 10)]:
                assert line("U7", pin) == line(f"R{r}", 1)
                assert line(f"R{r}", 2) == line("PL7", target)
            assert line("U7", 55) == line("U3", 8)
            assert line("U7", 56) == line("U2", 8)
            assert line("U7", 49) == line("U5", 2)
            assert line("U7", 48) == line("D1", 1)
            assert line("U7", 3) == line("U6", 3) == line("PL8", 4)
            assert line("PL8", "CP") == line("U1", 22)
    if name in ("DIV", "DIV-LM399", "ADA-IO", "DDS", "ACV", "EDL", "DCG", "DCG-12", "FPGA"):
        prefix = name.split("-LM")[0].removesuffix("-12").replace("-", "")
        assert all(c.get("ref").startswith(prefix + ".") for c in parts)
        signals = {pin: signal for signal, pins in nets.items() for pin in pins}

        def net(ref, pin):
            return signals[(prefix + "." + ref, str(pin))]

        mcu, txpin, rxpin, opto, tx, rx, pull, j1, j2 = {
            "ADAIO": ("U1", 15, 14, "U2", "R1", "R2", "R8", "JP1", "JP2"),
            "DIV": ("U1", 15, 14, "U2", "R2", "R3", "R24", "JP1", "JP2"),
            "DDS": ("U2", 10, 9, "U1", "R3", "R1", "R5", "JP4", "JP5"),
            "ACV": ("U2", 3, 2, "U1", "R1", "R2", "R4", "JP1", "JP2"),
            "EDL": ("U2", 15, 14, "U1", "R2", "R3", "R7", "JP1", "JP2"),
            "DCG": ("U2", 10, 9, "U1", "R4", "R2", "R5", "JP4", "JP5"),
            "FPGA": ("U1", 10, 9, "U4", "R6", "R5", "R8", "JP1", "JP2"),
        }[prefix]
        out_port, in_port = ("PL3", "PL4") if name == "ACV" else ("PL2", "PL3")
        assert net(mcu, txpin) == net(tx, 2)
        assert net(tx, 1) == net(out_port, 1) == net(out_port, 2) == net(j1, 2)
        assert net(rx, 1) == net(in_port, 1) == net(in_port, 2)
        assert net(rx, 2) == net(opto, 3)
        assert net(opto, 2) == net(in_port, 3) == net(in_port, 4)
        assert net(opto, 6) == net(mcu, rxpin) == net(pull, 2 if name == "FPGA" else 1)
        assert net("PL1", 13) == net(opto, 8) == net(out_port, 3) == net(j2, 2)
        assert net("PL1", 3) == net("PL1", 11) == net(opto, 5)
        # c’t 16/2008 p. 188 and FPGA 1.3 copper tie all six return pins.
        if name == "FPGA":
            assert net("PL1", 3) == net("PL1", 7) == net("U7", 9)
        else:
            assert net("PL1", 3) != net("PL1", 7)
        for pin in range(1, 15, 2):
            assert net("PL1", pin) == net("PL1", pin + 1)
        for pin in (7, 8, 9, 10):
            assert net(out_port, pin) == net(in_port, pin)
        if prefix == "DCG":
            retrofit = dict(C12="150p", R25="2k2", R41="4k7",
                            U10=None, U13=None, C24=None, R40=None, D4=None, C32=None)
            check_population(cli, schematic, tmp, "Retrofit", retrofit)
            check_population(cli, schematic, tmp, "Feb2008", dict(
                retrofit, C12="2n2", C27="150p", R32="470R", R27="12k", R30="0R"))
            assert net("U2", 9) != net("U1", 5)
            assert net("U2", 26) == net("R29", 1) == net("R31", 1)
            assert net("R29", 2) == net("PL6", 4) == net("PL1", 7)
            assert net("R47", 2) == net("U1", 8)
            assert net("U5", 1) == net("R17", 2) != net("U13", 1)
            assert net("U9", 5) == net("U8", 10) == net("U8", 7)
            assert net("U2", 29) == net("U7", 6)
            assert net("PL7", 2) == net("R60", 1) == net("R21", 2)
            assert net("PL7", 3) == net("R59", 1) == net("U5", 5)
            assert len({net("PL7", pin) for pin in range(1, 5)}) == 4
            for pin, cpu in enumerate([19, 20, 42, 43], 5):
                assert net("PL6", pin) == net("U2", cpu)
            for i, shunt in enumerate([57, 53, 54, 55]):
                assert net("U12", 4+i) == net("R45", 2+i) == net(f"Q{i+8}", 1 if i<2 else 2)
                assert net("U12", 13-i) == net(f"R{shunt}", 1) == net(f"Q{i+8}", 3)
                assert net("PL7", 4) == net(f"Q{i+8}", 2 if i<2 else 1)
            if name == "DCG":
                assert net("U7", 6) == net("U3", 1) == net("U4", 6)
        if name == "EDL":
            check_population(cli, schematic, tmp, "SO8", dict(U4=None, U5=None))
            assert all(net("U4", pin) == net("U5", pin) for pin in range(1, 9))
            assert net("U14", 1) == net("PL8", 4) == net("U2", 23)
            assert net("U14", 2) == net("PL8", 5) == net("U2", 22)
            assert net("U14", 7) == net("U14", 8) != net("U14", 4)
            assert net("U7", 8) == net("R28", 2)
            assert net("U7", 9) == net("R46", 1)
            for i, (gate, shunt) in enumerate([(54, 66), (61, 68), (65, 64), (62, 63)]):
                assert net("U7", 4 + i) == net(f"R{gate}", 1) == net("R27", 2 + i)
                assert net("U7", 13 - i) == net(f"R{shunt}", 1) == net(f"Q{i+4}", 3)
                assert net(f"R{shunt}", 2) == net("PL11", 4) != net("PL11", 3)
    if name in ("DIV", "DIV-LM399"):
        assert nets["/Controller/DIV.U1:XTAL2"] == {
            ("DIV.U1", "12"), ("DIV.XTAL1", "2"), ("DIV.C2", "1")
        }
    print(f"{name:10} {len(parts):4} parts  {len(nets):4} nets  "
          f"{len(errors):3} ERC errors  {len(missing):3} missing part links")
    return {p.get("ref") for p in parts}, bool(errors or missing)


def compare_references(tmp):
    def read(name):
        tree = ET.parse(tmp / (name + ".xml"))
        parts = {c.get("ref"): (c.findtext("value"), c.findtext("footprint"))
                 for c in tree.findall("./components/comp")}
        return parts, tree.findall("./nets/net")

    standard, fixed = read("DIV")
    precision, adjustable = read("DIV-LM399")
    assert standard == precision
    common = standard.keys()
    fixed_only = {"DIV.U3"}
    adjustable_only = {"DIV." + ref for ref in "U5 U8 R17 R18 R21 R22 R26 R27 C14".split()}
    for name, unused in [("DIV", adjustable_only), ("DIV-LM399", fixed_only)]:
        components = ET.parse(tmp / (name + ".xml")).findall("./components/comp")
        omitted = {c.get("ref") for c in components if c.find("property[@name='dnp']") is not None}
        assert fixed_only | adjustable_only <= common
        assert omitted & (fixed_only | adjustable_only) == unused, (name, omitted)

    def connections(nets):
        return {frozenset((p.get("ref"), p.get("pin")) for p in net
                          if p.get("ref") in common) for net in nets} - {frozenset()}

    assert connections(fixed) == connections(adjustable)

    digital, controlled = read("ACV")
    manual, standalone = read("ACV-MANUAL")
    common = digital.keys() & manual.keys()
    assert len(common) == 90
    assert {r for r in common if digital[r] != manual[r]} == {"ACV.C19", "ACV.C21"}
    assert connections(controlled) == connections(standalone)
    manual_only = "S1 PL8 UA1 L2 R13 R18 C7 C13 C18".split() + [f"D{i}" for i in range(1, 11)]
    assert manual.keys() - common == {"ACV." + ref for ref in manual_only}
    controller_only = ("PL1 PL3 PL4 PL5 PL6 PL7 U1 U2 U3 U4 JP1 JP2 JP3 JP4 JP5 LED1 L1 XTAL1 "
                       "R1 R2 R3 R4 R5 R6 R7 R8 R9 R11 R12 D11 D12 D13 D14 "
                       "C1 C2 C3 C4 C5 C6 C8 C9 C10 C11 C12 C15 C16").split()
    assert digital.keys() - common == {"ACV." + ref for ref in controller_only}

    full, external_adc = read("DCG")
    reduced, internal_adc = read("DCG-12")
    common = full.keys() & reduced.keys()
    assert not reduced.keys() - common
    assert full.keys() - common == {
        "DCG." + ref for ref in "U3 U4 R10 R11 R12 R13 R14 R15 C6 C7 C9".split()}
    assert {r for r in common if full[r] != reduced[r]} == {
        "DCG.U7", "DCG.R17", "DCG.R18", "DCG.R33"}
    assert connections(external_adc) == connections(internal_adc)


def check_div_layout():
    """Both DIV assembly projects must produce the same physical PCB."""
    def geometry(name):
        board = (ROOT / name / (name + ".kicad_pcb")).read_text(encoding="utf-8")
        board = re.sub(r'\s*\((?:uuid|path|sheetfile|sheetname) "[^"]*"\)', '', board)
        return sorted(re.split(r'\n(?=\t\()', board.replace(" dnp)", ")")))

    assert geometry("DIV") == geometry("DIV-LM399"), "DIV assembly layouts differ"


def check_dcg_shield():
    """Compare every numbered plug pad to its host after one translation."""
    def contacts(board, prefix, layer):
        source = (ROOT / board / (board + ".kicad_pcb")).read_text(encoding="utf-8")
        points = {}
        for block in source.split("\n\t(footprint ")[1:]:
            ref = re.search(r'\(property "Reference" "([^"]+)"', block)[1]
            if ref not in (prefix + "10", prefix + "13"):
                continue
            assert re.search(r'\(layer "([^"]+)"', block)[1] == layer, ref
            x, y, *angle = map(float, re.search(r'\(at ([^)]*)\)', block)[1].split())
            degrees = angle[0] if angle else 0
            assert degrees % 90 == 0
            # KiCad stores the flipped pad coordinates in the board footprint.
            for pin, dx, dy in re.findall(
                    r'\(pad "(\d+)" thru_hole \w+\s+\(at ([-\d.]+) ([-\d.]+)', block):
                u, v = float(dx), float(dy)
                for _ in range(int(degrees / 90) % 4):
                    u, v = v, -u
                points[ref[-2:], int(pin)] = (round((x + u) * 1000), round((y + v) * 1000))
        assert len(points) == 14, board
        x0, y0 = points["10", 1]
        return {key: (x - x0, y - y0) for key, (x, y) in points.items()}

    shield = contacts("DCG-FIX", "DCGFIX.PL", "B.Cu")
    assert shield["13", 1] == (25400, 17780)
    for host in ("DCG", "DCG-12"):
        assert contacts(host, "DCG.U", "F.Cu") == shield, host


def check_layouts(cli, work):
    """Resolve models, check placement and require continuity on every board."""
    check_dcg_shield()
    check_div_layout()
    share = Path(shutil.which(str(cli)) or cli).resolve().parent.parent / "share/kicad"
    stock = Path(os.environ.get("KICAD10_FOOTPRINT_DIR", share / "footprints"))
    models = Path(os.environ.get("KICAD10_3DMODEL_DIR", share / "3dmodels"))
    used = {}
    count = 0
    for project in sorted(ROOT.glob("*/*.kicad_pro")):
        board = project.with_suffix(".kicad_pcb")
        parts = ET.parse(work / (project.stem + ".xml")).findall("./components/comp")
        population = []
        for component in parts:
            fp = component.findtext("footprint")
            lib, name = fp.split(":")
            base = ROOT / "libraries" if lib == "ctLab" else stock
            module = base / (lib + ".pretty") / (name + ".kicad_mod")
            paths = model_paths(module.read_text(encoding="utf-8"), project.parent, models)
            assert paths, (component.get("ref"), "no 3D model", fp)
            used[fp] = paths
            count += 1
            if component.find("property[@name='exclude_from_board']") is None:
                population.extend(paths)

        source = board.read_text(encoding="utf-8")
        blocks = source.split("\n\t(footprint ")[1:]
        expected = {c.get("ref") for c in parts if c.find("property[@name='exclude_from_board']") is None}
        placed = {re.search(r'\(property "Reference" "([^"]+)"', b)[1]: b for b in blocks}
        if project.stem == "RPI8":
            # Board-only NPTHs. Only the two front holes carry zinc bracket models.
            mounts = {f"RPI8.H{i}" for i in range(1, 9)}
            assert {r for r, f in placed.items() if "(attr board_only" in f} == mounts
            for ref in mounts:
                block = placed[ref].split("\n\t)")[0]
                assert "np_thru_hole" in block
                if ref in {"RPI8.H7", "RPI8.H8"}:
                    assert block.startswith('"ctLab:SCHROFF-60807-181"')
                    population.append((ROOT / "libraries/ctLab.3dshapes/SCHROFF-60807-181.step").resolve())
            expected |= mounts
        assert placed and len(placed) == len(blocks) and placed.keys() == expected, board
        if project.stem in ("DCG", "DCG-12", "DCP"):
            ref = project.stem.split("-")[0] + ".PL6"
            header = placed[ref]
            assert header.startswith('"ctLab:Molex_Mini-Fit_Jr_5566-08A_')
            assert re.search(r'\(at [\d.]+ [\d.]+ -90\)', header.split('(property')[0]), ref
        if project.stem == "FPGA":
            rear_caps = {ref for ref, block in placed.items()
                         if re.fullmatch(r"FPGA\.C\d+", ref) and
                         re.search(r'\(layer "([^"]+)"', block)[1] == "B.Cu"}
            assert rear_caps == {f"FPGA.C{i}" for i in (4, 7, 8, 9, 10, 13, 14, 15)}
            assert '"Value" "22µ 16V Ta"' in placed["FPGA.C6"]
        if project.stem in {"ADC192", "TRMSC"}:
            # Follow Edge.Cuts from the top edge to the left edge across the physical notch.
            corner = [(82.0675, 50)]
            if project.stem == "ADC192":
                corner.extend([(82.0675, 65.24), (81.4325, 65.875)])
            else:
                corner.append((82.0675, 65.875))
            corner.append((50, 65.875))
            edges = set()
            for line in re.findall(r'^\t\(gr_line\n(.*?)^\t\)', source, re.M | re.S):
                if '(layer "Edge.Cuts")' in line:
                    edges.add(frozenset(tuple(map(float, xy.split())) for xy in
                                        re.findall(r'\((?:start|end) ([^)]+)\)', line)))
            for a, b in zip(corner, corner[1:]):
                assert frozenset((a, b)) in edges, (board, a, b)
        if project.stem == "IO8-32":
            positions = {}
            for block in source.split("\n\t(footprint ")[1:]:
                ref = re.search(r'\(property "Reference" "IO8\.([^"]+)"', block)
                at = re.search(r'\(at ([\d.]+) ([\d.]+)', block)
                positions[ref[1]] = tuple(round(float(x) * 1000) for x in at.groups())
            headers = [positions[f"PL{i}"] for i in range(1, 6)]
            ports = [positions[f"U{i}"] for i in range(1, 5)]
            assert len({y for x, y in headers}) == len({y for x, y in ports}) == 1
            assert [x for x, y in headers] == [headers[0][0] + i * 20320 for i in range(5)]
            assert [x for x, y in ports] == [headers[i][0] + 2921 for i in (0, 1, 3, 4)]
        assert sorted(model_paths(source, project.parent, models)) == sorted(population), board
        out = work / (project.stem + ".drc.json")
        subprocess.run([cli, "pcb", "drc", "--schematic-parity", "--all-track-errors",
                        "--refill-zones", "--format", "json",
                        "-o", out, board], check=True, stdout=subprocess.DEVNULL)
        report = json.loads(out.read_text(encoding="utf-8"))
        print(project.stem, len(report["unconnected_items"]), "unrouted connections")
        assert not report["unconnected_items"], (project.stem, report["unconnected_items"][:3])
        for section in ("schematic_parity", "violations"):
            assert not report[section], (project.stem, section, report[section][:3])
    print(count, "components,", len(used), "footprints with resolved models")


def model_paths(source, project, models):
    paths = []
    for raw in re.findall(r'\(model\s+"([^"]+)"', source):
        path = Path(raw.replace("${KIPRJMOD}", str(project))
                    .replace("${KICAD10_3DMODEL_DIR}", str(models))).resolve()
        assert path.is_file() and path.stat().st_size, path
        paths.append(path)
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="kicad-cli")
    parser.add_argument("--layouts", action="store_true",
                        help="Require installed 3D models and check routing and schematic parity on every board")
    parser.add_argument("--strict", action="store_true", help="Fail on ERC errors or missing part links")
    args = parser.parse_args()
    boards = set()
    with TemporaryDirectory() as work:
        harness, failed = check(ROOT / "ctLab.kicad_pro", args.cli, Path(work))
        for project in sorted(ROOT.glob("*/*.kicad_pro")):
            parts, problems = check(project, args.cli, Path(work))
            boards.update(parts)
            failed |= problems
        compare_references(Path(work))
        if args.layouts:
            check_layouts(args.cli, Path(work))
    assert not harness - boards, sorted(harness - boards)
    return int(args.strict and failed)


if __name__ == "__main__":
    raise SystemExit(main())
