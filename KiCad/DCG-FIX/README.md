# DCG current regulator retrofit

The [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) contains two different sets of values for this optional daughterboard. The standalone circuit is in `Schematics/schem_DCG-bugfix.pdf`. The updated host drawing `Schematics/schem_DCG2_mit_bugfix2.pdf` dated 22 February 2008 integrates the board using three-digit part numbers. DCGFIX.R1 corresponds to R001 there. This project uses the standalone designators.

## Choose a matched pair of BOMs

| DCG or DCG-12 host | DCG-FIX | Changes on DCG-FIX |
| --- | --- | --- |
| Default | No daughterboard | Keep DCG.U10 and DCG.U13 |
| Retrofit | Default | R1 = 1 kΩ, R5 = 4.7 kΩ |
| Feb2008 | Feb2008 | R1 = 4.7 kΩ, R5 = 1 kΩ |

The host variants omit U10, U13, D4, R40, C24 and the extra output capacitor C32. Both select 2.2 kΩ for R25 and 4.7 kΩ for R41. R52 is already 1.8 kΩ. The standalone option uses C12 = 150 pF. The February option instead uses C12 = 2.2 nF, C27 = 150 pF, R27 = 12 kΩ, R30 = 0 Ω and R32 = 470 Ω. These are assembly overrides. The default host schematic still shows the original footprints and all of their copper connections.

## Mating and feedback

PL10 plugs into the DCG.U10 position and PL13 into DCG.U13. Fit sockets on the host. Connect DCGFIX.PL1 pin 1 to DCG.U6 pin 2, the node shared by R17 and R18. The two plug footprints use the host DIP numbering viewed from above the assembled boards. Check pin 1 alignment, relative socket positions, drill size and pin length against the selected [DIP headers](https://www.marutsu.co.jp/contents/shop/marutsu/ds/12032-dip-header.pdf) before layout.

PL10.2 carries current feedback into the non-inverting input of the replacement LF411. PL10.3 brings the command to the inverting node through R1. PL10.6 is deliberately unused. D1 and R3 couple the output to the host voltage amplifier. Q1 reports the current mode through PL13.5, with PL13.4 as its return.

With C1 = 2.2 nF the series feedback branch changes impedance around 1/(2π × R5 × C1), or 15.4 kHz in the standalone version and 72.3 kHz in the February version. R5/R1 changes from 4.7 to 0.213. On the host the R25/C12 transition moves from 482 kHz to 32.9 kHz. These estimates describe the RC branches. Check loop stability, start-up, no-load operation and the current-to-voltage transition with the actual load. Neither assembly has been bench-tested here.
