# DIV assembly checks

**DIV.R13 is optional on both DIV boards.** The [article’s LF411 discussion](../../ctLab/0802%20messwerkeln-291398.md#L40) calls for the 10 kΩ offset trimmer only if U6 pin 6 exceeds a few tens of millivolts at zero input and gain 10. The shared acquisition sheet marks R13 DNP, so the default assembly leaves its three pads empty. Its Bourns 3296W footprint and STEP model remain on the PCB. The end terminals connect to U6 pins 1 and 5 and the wiper connects to V−.

The [article](../../ctLab/0802%20messwerkeln-291398.md) names an 0806 package for R23. The [Heise schematic archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) lists it as a 4.7 kΩ surface-mount part without a size. Both DIV projects assume 0805. Check the selected resistor dimensions and voltage rating before layout.

R38 uses the 0.1 Ω, 1% shunt value. The [A-H2](https://www.isabellenhuette.com/hubfs/143808517/files/Data%20sheets/A-H.pdf) footprint provides 27.5 mm current-terminal spacing and two unused sense pads. The drawing measures at the current terminals. A 1 mΩ parasitic resistance in the measured path adds 1% of the nominal shunt resistance.

With V = IR and P = I²R, 1 A produces 100 mV and 0.1 W. At 10 A this becomes 1 V and 10 W. The 10 A terminal marking alone does not establish a continuous thermal rating. Check the chosen part, cooling, PCB copper and fuse before use.

[DIV-LM399](../DIV-LM399/DIV-LM399.kicad_pro) shares the range, acquisition and controller sheets. Only the reference circuitry changes. See also the [TRMSC population](../TRMSC/README.md) and [PS3-2 relay check](../PS3-2/relay-supply.md).

## Unrouted PCB

[DIV](DIV.kicad_pcb) and [DIV-LM399](../DIV-LM399/DIV-LM399.kicad_pcb) share the same 160 × 100 mm outline, mounting pattern and placement for common parts. The [article image](../../Attachements/messwerkeln-291398-01.jpeg) and the DIV3 silk and copper plots in the Heise archive guide the placement. Origins use a 5 mil grid. Package pitch and edge dimensions remain metric where required. The base board takes U3. The other project replaces it with the LM399 circuit.

- The original R38 holes are about 800 mil apart, or 20.32 mm. The A-H2 footprint adds 7.18 mm between terminals, so its body moves toward the upper right. Check its mounting, temperature rise, trace resistance and clearance to PL8 before routing.
- The WAGO blocks face the board edge. On each, pad 2 is common and sits above pad 1 in the board view. This reverses the order shown in the article. The silk labels follow the netlist. Check the panel wiring and accessibility.
- Confirm the eight mounting holes, fuse carrier, relay clearances and daughterboard clearance against actual hardware. The placement does not establish a safe input range or a continuous current rating.
