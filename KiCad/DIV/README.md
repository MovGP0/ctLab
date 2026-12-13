# DIV assembly checks

The [article](../../ctLab/0802%20messwerkeln-291398.md) names an 0806 package for R23. The [Heise schematic archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) lists it as a 4.7 kΩ surface-mount part without a size. Both DIV projects assume 0805. Check the selected resistor dimensions and voltage rating before layout.

R38 uses the 0.1 Ω, 1% shunt value. The [A-H2](https://www.isabellenhuette.com/hubfs/143808517/files/Data%20sheets/A-H.pdf) footprint provides 27.5 mm current-terminal spacing and two unused sense pads. The drawing measures at the current terminals. A 1 mΩ parasitic resistance in the measured path adds 1% of the nominal shunt resistance.

With V = IR and P = I²R, 1 A produces 100 mV and 0.1 W. At 10 A this becomes 1 V and 10 W. The 10 A terminal marking alone does not establish a continuous thermal rating. Check the chosen part, cooling, PCB copper and fuse before use.

[DIV-LM399](../DIV-LM399/DIV-LM399.kicad_pro) shares the range, acquisition and controller sheets. Only the reference circuitry changes. See also the [TRMSC population](../TRMSC/README.md) and [PS3-2 relay check](../PS3-2/relay-supply.md).
