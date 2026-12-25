"""Export a SCHROFF trial strip and unpowered fallback faceplate prints. Run from repo root."""
from collections import Counter
import json
from pathlib import Path
import struct
import tempfile

import build as b

ROOT = Path(__file__).resolve().parent
TRIAL = ROOT / "Stock-fit"
BACKUP = TRIAL / "Backup"


def mesh(path, size, holes):
    data = path.read_bytes()
    assert len(data) == 84 + 50 * struct.unpack_from("<I", data, 80)[0]
    edges = Counter()
    for tri in struct.iter_unpack("<12x9f2x", data[84:]):
        a, c, d = tri[:3], tri[3:6], tri[6:]
        assert len({a, c, d}) == 3
        edges.update(((a, c), (c, d), (d, a)))
    assert all(n == 1 and edges[v, u] == 1 for (u, v), n in edges.items())
    points = {u for u, v in edges}
    assert len(points) - len(edges)//2 + len(edges)//3 == 2 - 2*holes
    for axis, target in zip(zip(*points), size, strict=True):
        assert abs(min(axis)) < .001 and abs(max(axis) - target) < .001


def strip(work):
    # A short length of blank 100 mm card. X=0 is the front PCB edge.
    name = "SCHROFF-60807-181-trial"
    b.box("Trial card", 0, 0, 0, 20, 100, 1.6, b.BLUE)
    for i, y in enumerate((5.55, 94.45)):
        b.cyl(f"PCB clearance {i+1}", [5.70, y, -1], 2.8, 4, cut="Trial card")
    old = b.OUT
    try:
        b.OUT = TRIAL
        b.make(name, work, ["--out", TRIAL/(name+".stl"), "--quality", "fine"], step=True)
    finally:
        b.OUT = old
    mesh(TRIAL/(name+".stl"), (20, 100, 1.6), 2)


def fallback(work, plate, width, holes):
    # Read the saved plate as a solid. Do not replay the sheet DXF exports.
    out = BACKUP / (plate.stem+"-fit-only.stl")
    info = work / (plate.stem+".json")
    b.run([b.SC, "run", plate, "--out", out, "--quality", "fine", "--json-out", info, "--quiet"])
    body, = json.loads(info.read_bytes())["bodies"]
    assert body["closed"]
    mesh(out, (width, 128.4, 2.5), holes)
    grams = body["volume_mm3"] * 1.27 / 1000
    print(out.name, f"{grams:.2f} g solid, EUR {grams * 1.15 * 49.99 / 1000:.2f} with 15% waste")


if __name__ == "__main__":
    BACKUP.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        strip(folder)
        fallback(folder, ROOT/"RPI8/RPI8-Panel.sc", 40.34, 9)
        fallback(folder, ROOT/"EFP-Panel.sc", 50.50, 12)
