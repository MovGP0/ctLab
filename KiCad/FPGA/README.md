# FPGA module

**Hold expansion card installation.** The current footprint nets on all three FPGA sockets assign V++ to a1/b1 and V− to a4/b4. ADA-IO, AD16-8 and DA12-8 assign these rails to a32/b32 and a29/b29. For example, DA12-8 uses a1 for clock and a4 for load. A straight same-number connection would apply supply voltages to signals. Verify end numbering, row assignment, ground and continuity against the physical connector and original artwork before routing or applying power. Mechanical keying alone cannot establish electrical compatibility.

Open [FPGA.kicad_pro](FPGA.kicad_pro). Select the **DualClock** assembly to populate both U2 (64 MHz) and U3 (50 MHz) in the BOM and 3D view. The default assembly leaves U2 empty. Both oscillators reference the same DIP-14 model. The root follows c’t 16/2008 p. 188. [Spartan](Spartan.kicad_sch) follows p. 190. The board uses [the common supply input](../shared/PowerInput.kicad_sch) and [a separate Opto-Bus sheet](OptoBus0805.kicad_sch) because the parts list specifies 0805 for R5, R6 and R8.

## Connector and assembly decisions

- U7 uses [DS099 table 90](https://www-wjp.cs.uni-saarland.de/lehre/hadeprak/block_ss13/Upload/ds099%20-%20Spartan-3%20FPGA%20Family%20Data%20Sheet.pdf#page=131). Signal names use the physical TQ144 pin number. CONN1 and CONN2 carry the same 24 pairs. CONN3 takes the 24 N signals on row a. The drawing leaves their row b counterparts open despite the text describing duplicated contacts. Confirm continuity against hardware before plugging in an ADA-IO card. CONN3 also omits 3.3 V at position 11.
- VGA uses nine expansion lines for RGB. Horizontal sync shares U7.87 with the expansion headers. Vertical sync uses U7.85. Avoid simultaneous drivers. CONN4's shell is assigned to DGnd pending chassis review.
- PL5 pin 10 is 3.3 V. PL4 and PL6 use 5 V. PL7 pin 2 is 5 V for the optional adapter. Only pins 4, 6, 8 and 10 carry JTAG signals, in TMS, TCK, TDO, TDI order.
- PL8 uses a [Hirose DM1AA-SF-PEJ(82)](https://datasheet.octopart.com/DM1AA-SF-PEJ-Hirose-datasheet-62290574.pdf#page=3) as a layout alternative. The drawing for FPS009-2700-0 was unavailable. Check the ejector and board edge. CP goes to PC3, SW and the shell to ground. WP is unused.
- U2 is optional. The ACOL oscillator footprint maps the article's four logical terminals to DIP positions 1, 7, 8 and 14. Use the 3.3 V version. C6 follows the schematic and parts list as a 22 µF tantalum capacitor. The assembly caption counts it among the 100 nF back-side parts. Confirm placements against the layout.

## Voltage checks before hardware

CONN4 uses the [EDAC 634 connector drawing](https://files.edac.net/edac/content/series/og/English/EDAC%20633%20634%20Series%20D-sub%20Connectors%20English%20Ordering%20Guide.pdf#page=3). The 2.54 mm row pitch and 8.89 mm front-row offset place the board edge 13.97 mm from row one. The custom footprint marks that edge on Dwgs.User. Check the mating face and shell clearance before routing.

The article circuit has been retained. **The following margins are unresolved.** See [Spartan-3 recommended conditions, table 31](https://www-wjp.cs.uni-saarland.de/lehre/hadeprak/block_ss13/Upload/ds099%20-%20Spartan-3%20FPGA%20Family%20Data%20Sheet.pdf#page=58).

1. VccInt requires 1.140–1.260 V. Grounding ADJ sets U5 to its reference voltage. The [LM317 table](https://www.ti.com/lit/ds/symlink/lm317.pdf#page=8) gives 1.20–1.30 V under the specified conditions. Typical 1.25 V leaves 10 mV of upper margin. A 1.30 V part exceeds the limit by 40 mV. With only 3.3 − 1.25 = 2.05 V of headroom, also check dropout and minimum load. Consider a regulated 1.2 V supply before layout.
2. VccAux requires 2.375–2.625 V. At exactly 3.3 V the required D1 drop is 0.675–0.925 V. The diode drop varies with load and temperature. Verify the rail during startup, programming and operation, or specify an accurate 2.5 V regulator.
3. At nominal VccAux the recommended upper input limit for dedicated pins is 2.8 V. A series resistor alone does not define a safe logic high. For example, 5 V through 220 Ω into a hypothetical 2.8 V clamp gives 10 mA. With a 5 V source and 200 Ω total on a JTAG line the same estimate is 11 mA. These are screening calculations, not allowable injection currents. Verify level translation in both directions before connecting the programmer.
4. For SD inputs the ideal unloaded divider gives 5 × 1000 / (470 + 1000) ≈ 3.40 V. Check this at supply and component tolerances and verify edges at the selected SPI clock.

## Unrouted PCB

The [layout](FPGA.kicad_pcb) follows the [article image](../../Attachements/loetfreies-basteln-291660-06.jpeg), the [assembled board](../../Attachements/loetfreies-basteln-291660-01.jpg) and the FPGA 1.3 silk plot. The separate JTAG adapter is outside the 160 × 100 mm outline. Placement uses a 5 mil grid. The three DIN sockets retain their 900 mil spacing but move 20 mil (0.508 mm) toward the controller to clear the SD socket legend. See the [NFF drawing and mating check](../ADA-IO/README.md).

Confirm the board-to-panel fit of the SD and VGA openings. The VGA footprint uses its own mounting pattern and is shifted about 70 mil toward the SD socket for corner clearance. The unassigned prototyping holes and final signal legends remain open. Check the power end and row assignment of CONN3 electrically before installing a card.
