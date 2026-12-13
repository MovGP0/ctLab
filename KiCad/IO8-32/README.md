# IO8-32 expansion headers

The parts list groups PL6 with five 10-pin headers. The circuit drawing and `Schematics/schem_IO8-32.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) show the I²C expansion as six contacts. The schematic uses a 1 × 6 header.

| PL6 | Connection |
| --- | --- |
| 1, 2 | DVcc |
| 3 | SCL |
| 4 | SDA |
| 5, 6 | DGnd |

R10 and R11 pull the two signal lines up through 4.7 kΩ each. At 5 V the ideal low-state sink current is 5 / 4700 ≈ 1.06 mA per line. A second identical pair in parallel doubles the required current. Check the combined bus capacitance and pull-ups on any attached card.
