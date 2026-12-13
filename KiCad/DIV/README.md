# DIV assembly checks

**DIV.R13 is optional on both DIV assemblies.** The [article’s LF411 discussion](../../ctLab/0802%20messwerkeln-291398.md#L40) calls for the 10 kΩ offset trimmer only if U6 pin 6 exceeds a few tens of millivolts at zero input and gain 10. The shared acquisition sheet marks R13 DNP, so the default assembly leaves its three pads empty. Its Bourns 3296W footprint and STEP model remain on the PCB. The end terminals connect to U6 pins 1 and 5 and the wiper connects to V−.

The [article](../../ctLab/0802%20messwerkeln-291398.md) names an 0806 package for R23. The [Heise schematic archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) lists it as a 4.7 kΩ surface-mount part without a size. Both DIV projects assume 0805. Check the selected resistor dimensions and voltage rating before manufacture.

R38 uses the 0.1 Ω, 1% shunt value. The [A-H2](https://www.isabellenhuette.com/hubfs/143808517/files/Data%20sheets/A-H.pdf) footprint provides 27.5 mm current-terminal spacing and two unused sense pads. The drawing measures at the current terminals. A 1 mΩ parasitic resistance in the measured path adds 1% of the nominal shunt resistance.

With V = IR and P = I²R, 1 A produces 100 mV and 0.1 W. At 10 A this becomes 1 V and 10 W. The 10 A terminal marking alone does not establish a continuous thermal rating. Check the chosen part, cooling, PCB copper and fuse before use.

[DIV-LM399](../DIV-LM399/DIV-LM399.kicad_pro) shares the range, acquisition and controller sheets. Both projects describe **one PCB**. The [article](../../ctLab/0802%20messwerkeln-291398.md) calls for exactly one reference to be fitted.

| Assembly | Fit | Leave empty |
| --- | --- | --- |
| DIV | U3 | U5, U8, R17, R18, R21, R22, R26, R27, C14 |
| DIV-LM399 | U5, U8, R17, R18, R21, R22, R26, R27, C14 | U3 |

U3 pin 6 and U5 pin 6 share the VREF copper. Fitting both would connect two active outputs. KiCad checks DNP pins too, so both projects exclude this specific output pair from ERC. The [project checks](../check_projects.py) verify the two populations, netlists and physical layout match these constraints. Update both layout copies together.

See also the [TRMSC population](../TRMSC/README.md) and [PS3-2 relay check](../PS3-2/relay-supply.md).

## Shared routing draft

[DIV](DIV.kicad_pcb) and [DIV-LM399](../DIV-LM399/DIV-LM399.kicad_pcb) share the same 160 × 100 mm outline, mounting pattern and placement for common parts. The [article image](../../Attachements/messwerkeln-291398-01.jpeg) and the DIV3 silk and copper plots in the Heise archive guide the placement. Origins use a 5 mil grid. Package pitch and edge dimensions remain metric where required. Both reference footprints stay on the board, including the unpopulated option.

- The original R38 holes are about 800 mil apart, or 20.32 mm. The A-H2 footprint adds 7.18 mm between terminals, so its body moves toward the upper right. Check its mounting, temperature rise, trace resistance and clearance to PL8.
- The WAGO blocks face the board edge. On each, pad 2 is common and sits above pad 1 in the board view. This reverses the order shown in the article. The silk labels follow the netlist. Check the panel wiring and accessibility.
- Confirm the eight mounting holes, fuse carrier, relay clearances and daughterboard clearance against actual hardware. The placement does not establish a safe input range or a continuous current rating.

Both drafts use the same copper for the input terminals, shunt, fuse, range contacts and relay drivers, following the [article](../../ctLab/0802%20messwerkeln-291398.md) and the DIV 3.2 top and bottom plots. The 1.25 mm PL8 feed runs around R38 and its unused sense holes. The 2 mm common link passes around PL8.1 on B.Cu. The fuse route clears the holder's center hole. The SW6 coil control changes layers at one via. The controller, acquisition, both references, supplies and returns are connected. Digital ground uses a front pour with a cutout around U1 and the oscillator. Analogue ground uses separate front and rear pours. Explicit returns follow the plot through the controller area. The layout has 995 segments and 79 vias.

The route follows the DIV 3.2 copper artwork with changes around the installed footprints. R6 moves to the 920 mil row to clear the 2 mm analogue return. Several passives face the opposite way to align their connections with the plots. The relay supply uses the plotted 1.25 mm feed and 0.625 mm continuation, passing above D1 to clear its connection to D3. The two assemblies passed KiCad connectivity, clearance and schematic parity checks. With footprint order normalized, their drill commands and Gerber geometry match for both copper layers, solder masks, silkscreens and outline.

The [width report](../trace-widths/routed.csv) flags the 0.625 mm section of DVgl+ against a 0.65 mm estimate. The 250 mA sensitivity case gives 45.8 mV on the 229.17 mm route from PL1.1 to U9.10. This is a hypothetical end-to-end load. The actual relay currents branch along the way.

**Width warning for both variants.** The 47.27 mm PL8.1 to R38.1 trace gives approximately 52.1 mV and 130 mW at 2.5 A using the [copper model](../trace-widths/README.md). The 10 A stress case gives approximately 208 mV and 2.08 W in that trace alone. The R38.2 to PL8.2 return adds 51 mV at 10 A before any parallel copper. Both isolated traces exceed the thermal estimate at 10 A. The ground pour now parallels the return, so its current distribution needs separate review. The 10 A input is unfused. Keep this as a stress case pending review. The routing preserves the plot widths and the estimate supplies warnings only.
