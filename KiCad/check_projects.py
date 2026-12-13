"""Check project roots, portable library paths, and cable continuity with KiCad 10."""

import argparse
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parent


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
    sheet, = netlist.findall("./design/sheet")
    assert sheet.get("name") == "/", project
    report = tmp / (name + ".json")
    subprocess.run(
        [cli, "sch", "erc", "--format", "json", "-o", report, schematic],
        check=True, stdout=subprocess.DEVNULL,
    )
    page, = json.loads(report.read_text(encoding="utf-8"))["sheets"]
    assert page["uuid_path"] == "/" + top["uuid"], project
    errors = [v for v in page["violations"] if v["severity"] == "error"]
    parts = netlist.findall("./components/comp")
    missing = [c.get("ref") for c in parts if not c.findtext("datasheet", "").startswith("http")
               or not c.findtext("footprint")]
    nets = {n.get("name"): {(p.get("ref"), p.get("pin")) for p in n}
            for n in netlist.findall("./nets/net")}
    if name == "ctLab":
        assert nets and all(len(pins) == 2 for pins in nets.values())
        assert nets["/DIV.PL7:Pin1"] == {("DIV.PL7", "1"), ("TRMSC.PL2", "2")}
    if name == "DIV":
        assert nets["/DIV.U1:XTAL2"] == {("DIV.U1", "12"), ("DIV.XTAL1", "2"), ("DIV.C2", "1")}
    print(f"{name:10} {len(parts):4} parts  {len(nets):4} nets  "
          f"{len(errors):3} ERC errors  {len(missing):3} missing part links")
    return {p.get("ref") for p in parts}, bool(errors or missing)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", default="kicad-cli")
    parser.add_argument("--strict", action="store_true", help="Fail on ERC errors or missing part links")
    args = parser.parse_args()
    boards = set()
    with TemporaryDirectory() as work:
        harness, failed = check(ROOT / "ctLab.kicad_pro", args.cli, Path(work))
        for project in sorted(ROOT.glob("*/*.kicad_pro")):
            parts, problems = check(project, args.cli, Path(work))
            boards.update(parts)
            failed |= problems
    assert not harness - boards, sorted(harness - boards)
    return int(args.strict and failed)


if __name__ == "__main__":
    raise SystemExit(main())
