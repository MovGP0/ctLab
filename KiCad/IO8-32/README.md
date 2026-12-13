# IO8-32 expansion headers

The parts list groups PL6 with five 10-pin headers. The circuit drawing and `Schematics/schem_IO8-32.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) show the I²C expansion as six contacts. The copper plot and component drawing show two rows of three pins. PL6 uses the [2 × 3 header](../../datasheets/Wurth-6130xx21121.pdf) with pin 1 at the lower left in the component view.

| PL6 | Connection |
| --- | --- |
| 1, 2 | DVcc |
| 3 | SCL |
| 4 | SDA |
| 5, 6 | DGnd |

R10 and R11 pull the two signal lines up through 4.7 kΩ each. At 5 V the ideal low-state sink current is 5 / 4700 ≈ 1.06 mA per line. A second identical pair in parallel doubles the required current. Check the combined bus capacitance and pull-ups on any attached card.

## Analogue header warning

**PL3 pin 10 carries DVcc in this layout. Check the mating cable before applying power.** The [article drawing](../../Attachements/modulbaukasten-291034-05.jpeg) on p. 217 of c’t 11/2007 shows the line from pin 10 continuing to the DVcc junction at PL6. Pin 9 goes to DGnd. The [archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) instead connects both pins to ground in `Schematics/schem_IO8-32.pdf` and bridges the two pads in `Layout/board_IO8-32.pdf`. This draft follows the article. Grounding pin 10 here would short the 5 V rail. Check continuity unpowered on the actual revision.

## Routed draft

The [board](IO8-32.kicad_pcb) follows the archived silk and copper plots. PL1 through PL5 use unshrouded 2 × 5 headers on 800 mil (20.32 mm) centers. The shrouded IDC footprints would overlap at this spacing. U1 through U4 are on the solder side, in line with their respective digital ports. PL3 is the analogue input. Allow room for the mating ribbon cable housings.

The filter capacitors use wider spacing than the drawing to accommodate the selected film packages. Confirm the [DIN mating pair](../ADA-IO/README.md) before assembly.

The [article layout](../../Attachements/modulbaukasten-291034-06.jpeg) uses fifteen wire links. The KiCad draft uses two layers with front copper for crossovers, 21 vias and a rear ground pour. The 32 port traces and the eight input dividers run on B.Cu. The SOIC banks keep their 800 mil pitch and common baseline. Their centers sit 115 mil to the right of each header's first pad to follow the copper pattern. The wider film capacitors require a spread of the lower filter traces. For the nominal 300 kΩ and 100 kΩ divider, a 10 V input gives 2.5 V. With 2.2 nF across 100 kΩ, the ideal source gives a pole at 1 / (2π × 75 kΩ × 2.2 nF) ≈ 965 Hz.
