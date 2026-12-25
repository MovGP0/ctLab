"""Build the 8 HP rectangular carrier from repo root with KiCad 10 and SolidCraft."""
import math
from pathlib import Path
import re
import shutil
import tempfile

import build as b
import bracket as angle

ROOT = b.OUT
PITCH = 8 * 5.08
WIDTH = PITCH - .30
SLOTS = [(x, y) for x in (7.45, WIDTH-7.45) for y in (3, 125.4)]
GAP = 19  # Adafruit 1992 body plus the Pi's 2.5 mm header base, verify mated.
SEAT = 28.725 - GAP
MIRROR = 41.41 + SEAT
TABS = (21.2, 89.2)
TAB_X = 11.2
BOARD = Path("KiCad/RPI8/RPI8.kicad_pcb").resolve()


def faceplate():
    b.cmd("parameters.add", name="plate", expression="2.5 mm")
    b.box("Faceplate", 0, 0, 0, WIDTH, b.HEIGHT, "plate")
    for i, (x, y) in enumerate(SLOTS):
        b.window(f"Rail slot {i}", x, y, 5.9, 3.3, 1.64)
    b.window("Replaceable insert", MIRROR-33.4, 55.2, 23.8, 60, 1.5)
    for x, ys, d in [(TAB_X, TABS, 2.8), (angle.PANEL_X, angle.PANEL_Y, 2.8)]:
        for i, y in enumerate(ys):
            b.cyl(f"Fixing {x} {i}", [x, y, -1], d, "plate + 2", cut="Faceplate")


def insert(model, standalone=False):
    # Reverse port order and shift both ears clear of the angle blocks.
    left = MIRROR-45.05
    x, y, z = (-left, -17.2, 3.2) if standalone else (0, 0, 0)
    face = 1.6 if model == "Pi3" else 2.4
    body = "Port insert"
    b.box(body, x+left, y+25.45, z-.2, 23.3, 59.5, face+.2, b.DARK)
    b.bevel(body, [[x+a, y+c, z+1] for a in (left, left+23.3) for c in (25.45, 84.95)],
            1.3, "Outer corners")
    for i, cy in enumerate(TABS):
        b.box(f"Ear {i}", x+TAB_X-4, y+cy-(4 if i == 0 else 5.7), z-3.2,
              8, 9.7, 3.2, join=body)
        b.cyl(f"Through hole {i}", [x+TAB_X, y+cy, z-4], 2.8, 5, cut=body)
    for i, (kind, offset) in enumerate(b.PORTS[model]):
        lo, hi, r = (MIRROR-42.3, MIRROR-26.9, 8.7) if kind == "LAN" else (
            MIRROR-42.25, MIRROR-24.55, 8.2)
        cy = y+83.2-offset
        b.box(f"{kind} opening {i}", x+lo, cy-r, z-1, hi-lo, 2*r, 5, cut=body)
        b.bevel(body, [[x+a, cy+c, z+1] for a in (lo, hi) for c in (-r, r)],
                .6, f"Opening corners {i}")


def mountings():
    for i, (y, front) in enumerate(zip(angle.CARD_Y, angle.PANEL_Y, strict=True)):
        b.screw(f"Carrier front {i}", [angle.PANEL_X, front, 2.5], 2.5, 6)
        b.sleeve(f"Carrier washer {i}", [b.BOARD, y, -angle.SEAT], b.X, 6, 2.7, .5, b.STEEL)
        b.screw(f"Carrier side {i}", [b.BOARD+.5, y, -angle.SEAT], 2.5, 8, b.X)
    for i, (x, y) in enumerate(SLOTS):
        b.screw(f"Rail screw {i}", [x, y, 2.5], 2.5, 8)
    for i, y in enumerate(TABS):
        b.screw(f"Insert bolt {i}", [TAB_X, y, 2.5], 2.5, 8)
        b.sleeve(f"Insert nut {i}", [TAB_X, y, -5.2], b.Z, 5.8, 2.5, 2, b.NYLON)
    for i, (u, v) in enumerate((u, v) for u in (78.5, 136.5) for v in (34.5, 83.5)):
        p = [b.BOARD, b.TOP-v, b.FRONT+u]
        b.screw(f"Pi bolt {i}", p, 2.5, 25, b.X, b.NYLON)
        b.sleeve(f"Pi nut {i}", [SEAT-3.9, *p[1:]], b.X, 5.2, 2.5, 2.3, b.NYLON)


def verify(name):
    check = b.inspect(name, "inspect.interference", skip_within="component")
    assert not check["pairs_not_checked"] and not check["count"], check["interferences"][:4]
    print(name, check["checked"], "bodies checked across components", flush=True)


def module(work, pattern, model="Pi5"):
    name = "RPI8-" + pattern + ("-" + model if model != "Pi5" else "") + "-Module"
    pcb = work / BOARD.name
    data = BOARD.read_text("utf8").replace("$"+"{KIPRJMOD}/../libraries", (BOARD.parent.parent/"libraries").as_posix())
    if pattern == "M":
        data = data.replace('IRM-30-5.step"\n\t\t\t(hide yes)', 'IRM-30-5.step"')
        data = data.replace('RACM30-05SK_277.step"', 'RACM30-05SK_277.step"\n\t\t\t(hide yes)')
    pcb.write_text(data, "utf8")
    shutil.copy(BOARD.with_suffix(".kicad_pro"), work)
    step = work / (name+"-pcb.step")
    options = []
    if model != "Pi5":
        refs = re.findall(r'\(property "Reference" "(RPI8\.[^"]+)"', data)
        refs.remove("RPI8.U1")
        options = ["--component-filter", ",".join(refs)]
        b.earlier_pi(model, GAP)
        out = b.OUT
        b.OUT = work
        try:
            b.make("Envelope-"+model, work, step=True)
        finally:
            b.OUT = out
        b.cmd("file.insert_step", path=str(work/("Envelope-"+model+".step")), name=model, link=False,
              matrix=[[-1, 0, 0, 41.405+SEAT], [0, -1, 0, 128.4], [0, 0, 1, 0]])
    b.run([b.CLI, "pcb", "export", "step", "--user-origin", "50x50mm", "--force",
           *options, "-o", step, pcb])
    b.cmd("file.insert_step", path=str(step), name="RPI8", link=False,
          matrix=[[0, 0, -1, b.BOARD], [0, 1, 0, b.TOP], [1, 0, 0, b.FRONT]])
    assert all(f"'RPI8.H{i}'" in step.read_text(errors="ignore") for i in (7, 8)), "missing stock brackets"
    faceplate()
    insert(model)
    mountings()
    b.cmd("view.save", name="Ports", camera=dict(target=[WIDTH/2, 64.2, 0], yaw=0,
                                                 pitch=math.pi/2, distance=196))
    bodies = b.make(name, work, step=True)
    verify(name)
    brackets = [a["bbox"] for a in bodies.values() if a["name"].startswith(angle.PART)]
    assert len(brackets) == 2
    for box, y in zip(sorted(brackets, key=lambda a: a["min"][1]), (11.65, 105.65)):
        for edge, target in [("min", (18.525, y, -8.6)), ("max", (28.725, y+11.1, 0))]:
            assert all(abs(a-b) < .001 for a,b in zip(box[edge], target)), box
    hidden = [a["bbox"] for a in bodies.values() if a["bbox"]["max"][2] < 0]
    print(name, "behind panel", min(box["min"][0] for box in hidden),
          max(box["max"][0] for box in hidden), flush=True)
    for a in bodies.values():
        assert -.001 <= a["bbox"]["min"][0] and a["bbox"]["max"][0] <= WIDTH+.001, a["name"]
    return name


def plates(work):
    faceplate()
    b.cmd("sheet.recognize", body="Faceplate", face=[3, 50, 2.5], name="Recognize aluminium sheet",
          new_rule="Aluminium 2.5")
    b.cmd("sheet.export_dxf", body="Faceplate", path=str(b.OUT/"RPI8-Panel.dxf"), units="mm", curves="arcs")
    b.make("RPI8-Panel", work, step=True)
    b.validate_dxf("RPI8-Panel.dxf", WIDTH, SLOTS)
    for model in b.PORTS:
        b.insert_file(work, model, insert)


def rack(work, pattern):
    b.frame(PITCH)
    b.covers()
    for name, path, shift in [
        ("RPI unit", b.OUT/f"RPI8-{pattern}-Module.step", 0),
        ("EFP unit", ROOT/"EFP-C6-Module.step", PITCH),
    ]:
        b.cmd("file.insert_step", path=str(path), name=name, link=False,
              matrix=[[1, 0, 0, shift], [0, 1, 0, 0], [0, 0, 1, 0]])
    # Route above the top guide, clear of the board and both cross rails.
    end = PITCH+b.EFP_X
    loop = -92.56
    b.box("XH carrier plug", 14.725, 92.7, -22.05, 7, 5, 10.8, b.NYLON)
    b.box("XH panel plug", end-5.4, 53.15, -29.285, 10.8, 5, 7, b.NYLON)
    points = [[14.725, 95.2, -16.65], [7, 95.2, -16.65], [7, 95.2, -36],
              [7, 123.5, -36], [7, 123.5, loop], [end, 123.5, loop],
              [end, 55.65, loop], [end, 55.65, -29.285]]
    anchors = [dict(occurrence="RPI unit" if i < 5 else "EFP unit", point=p,
                    **(dict(round=True, radius=5) if 0 < i < len(points)-1 else {}))
               for i, p in enumerate(points)]
    b.cmd("route.create", anchors=anchors, name="Panel link", od=4)
    b.cmd("route.body", route="Panel link", name="Bundled four wires", body_name="Panel loom")
    b.colors.setdefault(b.BLUE, []).append("Panel loom")
    b.cmd("view.save", name="Ports", camera=dict(target=[45.57, 64.2, 0], yaw=0,
                                                 pitch=math.pi/2, distance=196))
    b.cmd("view.save", name="Subrack", camera=dict(target=[213.21, 64.2, -85], yaw=-.26,
                                                   pitch=1.24, distance=555))
    name = f"Rack-{pattern}-C6"
    bodies = b.make(name, work, step=True)
    verify(name)
    length = bodies["Panel loom"]["volume_mm3"]/(math.pi*4)
    print("Cable centreline", length)
    assert abs(length-289.08) < .1
    return name


def previews(work):
    out = b.OUT
    for i, name in enumerate(("RPI8-M-Pi3-Module", "RPI8-M-Pi4-Module", "RPI8-R-Module")):
        b.cmd("file.insert_step", path=str(out/(name+".step")), name=name, link=False,
              matrix=[[1, 0, 0, i*47], [0, 1, 0, 0], [0, 0, 1, 0]])
    b.OUT = work
    try:
        b.make("Ports", work, step=True)
    finally:
        b.OUT = out
    b.snapshot(work/"Ports", "Front", 67.17, 64.2, 0, 184, 1050, 930)
    b.snapshot(out/"RPI8-M-Module", "Stack", 20, 64, -68, 273, 1200, 930, 1.16, .52)
    b.snapshot(out/"Rack-R-C6", "Installed", 213.21, 64.2, -90, 448, 1800, 850, -.08, 1.12)
    b.run([b.CLI, "pcb", "render", "--width", "1320", "--height", "940", "--rotate", "-20,5,8",
           "--zoom", "1.14", "--background", "opaque", "--quality", "high",
           "-o", BOARD.parent/"RPI8.png", BOARD])


if __name__ == "__main__":
    b.OUT = ROOT/"RPI8"
    b.OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        plates(folder)
        for option in ("R", "M"):
            module(folder, option)
        for older in ("Pi3", "Pi4"):
            module(folder, "M", older)
        for option in ("R", "M"):
            rack(folder, option)
        previews(folder)
