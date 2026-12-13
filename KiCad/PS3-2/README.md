# PS3-2 transformer options

The [routed PCB](PS3-2.kicad_pcb) follows the three transformer stations in the [original PS3-2 artwork](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). Each station accepts one transformer. The six regulators share a common line, with space above them for the mounting hardware.

| Assembly | Left | Center | Right |
| --- | --- | --- | --- |
| Default, BLOCK FL6 | TR1 | TR4 | TR5 |
| EI38, HAHN | TR2 | TR3 | TR6 |

Never populate both footprints at one station. The [local KiCad rules](PS3-2.kicad_dru) permit courtyard overlap only within those three pairs. Copper, drill and board-edge checks remain enabled. The physical drills for both options are present in either assembly. Keep the rules file with the project.

Confirm the chosen transformer's pinout, assembled height, mounting and clearance to the unused pads. The layout requires independent mains isolation, protection, creepage and thermal review before fabrication. See the [regulator capacitor notes](lm2940.md) and [relay supply check](relay-supply.md).

## Routing review

The B.Cu primary wiring follows the two lower buses and series links in `board_bottom_PS3-2.pdf`. The two transformer populations share these connections. Both faces carry secondary and regulator routing. Check the pad assignments for the actual transformer option, clearances under the unused footprints and the regulator mounting areas.
