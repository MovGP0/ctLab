# IO8-32 expansion headers

The parts list groups PL6 with five 10-pin headers. The circuit drawing and `Schematics/schem_IO8-32.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) show the I²C expansion as six contacts. The copper plot and component drawing show two rows of three pins. PL6 uses the [2 × 3 header](../../datasheets/Wurth-6130xx21121.pdf) with pin 1 at the lower left in the component view.

| PL6 | Connection |
| --- | --- |
| 1, 2 | DVcc |
| 3 | SCL |
| 4 | SDA |
| 5, 6 | DGnd |

R10 and R11 pull the two signal lines up through 4.7 kΩ each. At 5 V the ideal low-state sink current is 5 / 4700 ≈ 1.06 mA per line. A second identical pair in parallel doubles the required current. Check the combined bus capacitance and pull-ups on any attached card.

## Placement

The [board](IO8-32.kicad_pcb) follows the archived silk and copper plots. PL1 through PL5 use unshrouded 2 × 5 headers on 800 mil (20.32 mm) centers. The shrouded IDC footprints would overlap at this spacing. U1 through U4 are on the solder side, in line with their respective digital ports. PL3 is the analogue input. Allow room for the mating ribbon cable housings.

The filter capacitors use wider spacing than the drawing to accommodate the selected film packages. Confirm the [DIN mating pair](../ADA-IO/README.md) before routing.
