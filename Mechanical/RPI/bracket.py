"""SolidCraft fit envelope for SCHROFF 60807-181, local origin at the PCB hole."""
import tempfile
from pathlib import Path

import build as b

# Nominal working dimensions, see Stock-fit/README.md for the measurement gate.
SEAT = 6.10
HALF_WIDTH = 5.10
RISE = 5.05
PANEL_X = 28.725 - HALF_WIDTH
PANEL_Y = (14.70, 113.70)
CARD_Y = (19.75, 108.65)
PART = "SCHROFF-60807-181"


def generate(work):
    # Local X goes to the panel, Y up, Z away from the card. Upper mounting.
    # Rotate 180 degrees about X to use the other end of the through bore below.
    b.box(PART, SEAT-3, -3, 0, 3, 11.1, 2*HALF_WIDTH, b.STEEL)
    b.box("Side boss", SEAT-8.6, -3, 0, 5.7, 5.5, 2*HALF_WIDTH, join=PART)
    b.bevel(PART, [[SEAT-8.6,y,5] for y in (-3,2.5)], .65, "Boss corners")
    b.cyl("PCB M2.5", [0,0,-1], 2.5, 13, cut=PART)
    b.cyl("Plate M2.5", [SEAT-4,RISE,HALF_WIDTH], 2.5, 5, axis=b.X, cut=PART)
    old = b.OUT
    try:
        b.OUT = Path("KiCad/libraries/ctLab.3dshapes").resolve()
        b.make(PART, work, step=True)
        (b.OUT/(PART+".sc")).replace(old/"Stock-fit"/(PART+".sc"))
    finally:
        b.OUT = old


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        generate(Path(tmp))
