# FPGA module

**Keep ADA-IO cards out of CONN1 and CONN2.** These sockets carry 3.3 V at a11/b11 where all three cards connect ground. The cards also join independent FPGA signals across rows. CONN3 is the only candidate for these cards. Keep it unpopulated pending the checks below.

Open [FPGA.kicad_pro](FPGA.kicad_pro). Select the **DualClock** assembly to populate both U2 (64 MHz) and U3 (50 MHz) in the BOM and 3D view. The default assembly leaves U2 empty. Both oscillators reference the same DIP-14 model. The root follows c’t 16/2008 p. 188. [Spartan](Spartan.kicad_sch) follows p. 190. The board uses [the common supply input](../shared/PowerInput.kicad_sch) and [a separate Opto-Bus sheet](OptoBus0805.kicad_sch) because the parts list specifies 0805 for R5, R6 and R8.

## Expansion contacts

All three sockets have V++ at position 1, V-- at 4 and DVcc at 23. The [ADA-IO physical numbering review](../ADA-IO/README.md) explains the discrepancy in the printed backplane drawing. The [FPGA article](../../ctLab/0816%20loetfreies-basteln-291660.md) specifies that the FPGA sockets face the opposite way to ADA-IO. The fixing holes next to row b in `Layout/top_FPGA.pdf` place contact 1 at the bottom with PL1 on the left. The FPGA 1.3 silk marks V++ there. Rotating the socket on the board does not change mating contact numbers.

In the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip), `Dokumentation/FPGA-Pinbelegung.pdf` assigns FN21 to a32 and FP20 to b32 on the full slots. `Schematics/schem_FPGA-IO.pdf` shows only the N signals entering row a on CONN3. The article text and `Layout/bottom_FPGA.pdf` resolve the ambiguity. Copper bridges connect the a and b pads of all 24 N signals there. Both contacts at position 11 remain open.

| Contact | CONN3 | Card consequence |
| --- | --- | --- |
| 5, 6 | FN87, FN90 | IO8-32 SCL and SDA share VGA signals. Check the 5 V pull-ups and voltage translation. |
| 10 | DGnd | DA12-8 needs PC5 here. Ground disables U3 according to the [DG508B truth table](../../datasheets/DG508B-DG509B.pdf#page=2). |
| 11 | Open | No return at this position. Check return paths at 24 and, for analogue cards, 2 and 3. |
| 12 | FN100 | ADA-IO uses AREF. Review AD16-8 JP2 and DA12-8 JP1 before connecting a reference. |
| 32 | FN21 on both rows | AD16-8 and DA12-8 serial clock. |

Verify continuity, configuration-time pin states, drive direction and voltage levels for each card. DA12-8 requires an interface change to control EN. No rerouting of the original ground contact is assumed.

## Connector and assembly decisions

- U7 uses [DS099 table 90](https://www-wjp.cs.uni-saarland.de/lehre/hadeprak/block_ss13/Upload/ds099%20-%20Spartan-3%20FPGA%20Family%20Data%20Sheet.pdf#page=131). Signal names use the physical TQ144 pin number. CONN1 and CONN2 carry the same 24 pairs.
- VGA uses nine expansion lines for RGB. Horizontal sync shares U7.87 with the expansion headers. Vertical sync uses U7.85. Avoid simultaneous drivers. CONN4's shell is assigned to DGnd pending chassis review.
- PL5 pin 10 is 3.3 V. PL4 and PL6 use 5 V. PL7 pin 2 is 5 V for the optional adapter. Only pins 4, 6, 8 and 10 carry JTAG signals, in TMS, TCK, TDO, TDI order.
- PL8 uses a [Hirose DM1AA-SF-PEJ(82)](https://datasheet.octopart.com/DM1AA-SF-PEJ-Hirose-datasheet-62290574.pdf#page=3) as a layout alternative. The drawing for FPS009-2700-0 was unavailable. Check the ejector and board edge. CP goes to PC3, SW and the shell to ground. WP is unused.
- U2 is optional. The ACOL oscillator footprint maps the article's four logical terminals to DIP positions 1, 7, 8 and 14. Use the 3.3 V version. C6 is a top-mounted 22 µF tantalum. See the [caption discrepancy and RSpice calculation](C6.md).

## Voltage checks before hardware

CONN4 uses the [EDAC 634 connector drawing](https://files.edac.net/edac/content/series/og/English/EDAC%20633%20634%20Series%20D-sub%20Connectors%20English%20Ordering%20Guide.pdf#page=3). The 2.54 mm row pitch and 8.89 mm front-row offset place the board edge 13.97 mm from row one. The custom footprint marks that edge on Dwgs.User. Check the mating face and shell clearance before manufacture.

The article circuit has been retained. **The following margins are unresolved.** See [Spartan-3 recommended conditions, table 31](https://www-wjp.cs.uni-saarland.de/lehre/hadeprak/block_ss13/Upload/ds099%20-%20Spartan-3%20FPGA%20Family%20Data%20Sheet.pdf#page=58).

1. VccInt requires 1.140–1.260 V. Grounding ADJ sets U5 to its reference voltage. The [LM317 table](https://www.ti.com/lit/ds/symlink/lm317.pdf#page=8) gives 1.20–1.30 V under the specified conditions. Typical 1.25 V leaves 10 mV of upper margin. A 1.30 V part exceeds the limit by 40 mV. With only 3.3 − 1.25 = 2.05 V of headroom, also check dropout and minimum load. Consider a regulated 1.2 V supply before manufacture.
2. VccAux requires 2.375–2.625 V. At exactly 3.3 V the required D1 drop is 0.675–0.925 V. The diode drop varies with load and temperature. Verify the rail during startup, programming and operation, or specify an accurate 2.5 V regulator.
3. At nominal VccAux the recommended upper input limit for dedicated pins is 2.8 V. A series resistor alone does not define a safe logic high. For example, 5 V through 220 Ω into a hypothetical 2.8 V clamp gives 10 mA. With a 5 V source and 200 Ω total on a JTAG line the same estimate is 11 mA. These are screening calculations, not allowable injection currents. Verify level translation in both directions before connecting the programmer.
4. For SD inputs the ideal unloaded divider gives 5 × 1000 / (470 + 1000) ≈ 3.40 V. Check this at supply and component tolerances and verify edges at the selected SPI clock.

## Routed draft

The revision 1.3 [copper plots](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) guide the 48 direct U7 connections to CONN1 on F.Cu and the staggered 0.30 mm pairs to CONN2 on B.Cu. Only the N signal of each pair continues to the bridged contacts on CONN3. Pins a11 and b11 there remain open. R26–R29 face U7 to keep the JTAG leads short. The eight 100 nF underside positions follow the bottom plot. Routes around the SD and VGA footprints differ from the originals. Check signal timing, branch lengths and return paths on the shared SPI and expansion lines with the intended devices.

Page 188 of c’t 16/2008, `Schematics/schem_FPGA-MC.pdf` and both copper layers show PL1 pins 7 and 8 joining DGnd at this board along with pins 3, 4, 11 and 12. The FPGA parent connects the shared input sheet’s AGnd port to DGnd. This changes the return path for any connected supply. Verify the effect on other modules. A board-specific ERC exclusion covers just the two power flags on that return. The [checks](../check_projects.py) verify the six pins are tied to U7 ground.

Both ground pours use solid connections. Check thermal loading during soldering. The [width report](../trace-widths/routed.csv) leaves supply nets with vias or zones for separate review. DRC checks connectivity and clearances. The regulator and interface limitations above remain open.


The [layout](FPGA.kicad_pcb) follows the [article image](../../Attachements/loetfreies-basteln-291660-06.jpeg), the [assembled board](../../Attachements/loetfreies-basteln-291660-01.jpg) and the FPGA 1.3 silk plot. The separate JTAG adapter is outside the 160 × 100 mm outline. Placement uses a 5 mil grid. The three DIN sockets retain their 900 mil spacing but move 20 mil (0.508 mm) toward the controller to clear the SD socket legend. See the [NFF drawing and mating check](../ADA-IO/README.md).

Confirm the board-to-panel fit of the SD and VGA openings. The VGA footprint uses its own mounting pattern and is shifted about 70 mil toward the SD socket for corner clearance. The unassigned prototyping holes and final signal legends remain open. Check the power end and row assignment of CONN3 electrically before installing a card.
