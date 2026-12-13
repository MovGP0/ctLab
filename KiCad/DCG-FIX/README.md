# DCG-FIX plug-in shield PCB

[DCG-FIX](DCG-FIX.kicad_pcb) is an optional **current regulator shield** for [DCG](../DCG/DCG.kicad_pcb) and [DCG-12](../DCG-12/DCG-12.kicad_pcb). It operates only when attached to a host. Its two underside headers replace the host ICs at U10 and U13. A separate wire runs from PL1 to host U6 pin 2. Use the matching host and shield assembly options below.

The [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) contains two different sets of values for this optional daughterboard. The standalone circuit is in `Schematics/schem_DCG-bugfix.pdf`. The updated host drawing `Schematics/schem_DCG2_mit_bugfix2.pdf` dated 22 February 2008 integrates the board using three-digit part numbers. DCGFIX.R1 corresponds to R001 there. This project uses the standalone designators.

## Choose a matched pair of BOMs

| DCG or DCG-12 host | DCG-FIX | Changes on DCG-FIX |
| --- | --- | --- |
| Default | No daughterboard | Keep DCG.U10 and DCG.U13 |
| Retrofit | Default | R1 = 1 kΩ, R5 = 4.7 kΩ |
| Feb2008 | Feb2008 | R1 = 4.7 kΩ, R5 = 1 kΩ |

The host variants omit U10, U13, D4, R40, C24 and the extra output capacitor C32. Both select 2.2 kΩ for R25 and 4.7 kΩ for R41. R52 is already 1.8 kΩ. The standalone option uses C12 = 150 pF. The February option instead uses C12 = 2.2 nF, C27 = 150 pF, R27 = 12 kΩ, R30 = 0 Ω and R32 = 470 Ω. These are assembly overrides. The default host schematic still shows the original footprints and all of their copper connections.

## Routing draft

All traces are 0.375 mm on B.Cu, following the single-sided `Layout/bottom_DCG-bugfix.pdf` in the Heise archive. No jumper or via is needed on the shield itself. The separate PL1 wire to the host is still required. The U10 feedback trace passes around the right edge beside D1. R4, R5, D1, C1 and the tracks at the inline TO-92 packages accommodate the selected footprints. PL10 and PL13 retain their underside positions. The [layout check](../check_projects.py) compares every plug pin against both host boards.

## Mating and feedback

This 14-part board needs the host for power, feedback and the current command. Fit sockets at DCG.U10 and DCG.U13. The replacement LF411 goes on top of DCG-FIX. PL10 and PL13 go **underneath**, with pin numbers matching the host when viewed from above. PL13 pin 1 is 25.40 mm right and 17.78 mm below PL10 pin 1. Its notch faces right.

| Retrofit connection | Host connection | Function |
| --- | --- | --- |
| PL10 pins 1 and 5 | U10 pins 1 and 5 | R36 offset adjustment |
| PL10 pins 2 and 3 | U10 pins 2 and 3 | Current feedback and command |
| PL10 pins 4 and 7 | U10 pins 4 and 7 | V− and V+ |
| PL13 pins 4 and 5 | U13 pins 4 and 5 | Analog ground and current mode indication to U2.PD4 |
| PL1 pin 1 | U6 pin 2 | Separate wire to the junction of R17 and R18 |

PL10 pins 6 and 8 and PL13 pins 1, 2, 3 and 6 have no connection on the daughterboard. The [Aries 600 post headers](../../datasheets/Aries-12032.pdf) use a 7.62 mm row spacing, 2.54 mm pitch and 0.90 mm nominal finished holes. Check socket engagement, insulation, component heights under the board and the separate PL1 wire before assembly.

PL10.2 carries current feedback into the non-inverting input of the replacement LF411. PL10.3 brings the command to the inverting node through R1. PL10.6 is deliberately unused. D1 and R3 couple the output to the host voltage amplifier. Q1 reports the current mode through PL13.5, with PL13.4 as its return.

With C1 = 2.2 nF the series feedback branch changes impedance around 1/(2π × R5 × C1), or 15.4 kHz in the standalone version and 72.3 kHz in the February version. R5/R1 changes from 4.7 to 0.213. On the host the R25/C12 transition moves from 482 kHz to 32.9 kHz. These estimates describe the RC branches. Check loop stability, start-up, no-load operation and the current-to-voltage transition with the actual load. Neither assembly has been bench-tested here.
