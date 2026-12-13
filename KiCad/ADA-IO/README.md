# ADA-IO backplane

The [routing draft](ADA-IO.kicad_pcb) follows the [article](../../ctLab/0711%20modulbaukasten-291034.md) on p. 215 and the ADAC silk and copper plots in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The 160 × 100 mm outline uses a 5 mil placement grid and five slots on 900 mil centers (22.86 mm).

## Routing and width warnings

The five slots share parallel runs on B.Cu. The board uses 0.375 mm signals, 0.625 mm supply branches and 1.25 mm supply and return trunks. The separated F.Cu pours meet electrically through R3. B.Cu has DGnd fill. All layer changes use component holes. C2 was turned around so its AREF pad lies on the bus and its other pad returns to AGnd. Its origin was snapped to the 5 mil grid.

The [advisory check](../trace-widths/routed.csv) at 500 mA gives about 90 mV between R7.1 and JP2.2 on DVcc. This is a hypothetical end-to-end current. Measure the installed card loads and check each shared segment from PL1. The 0.625 mm links between paired PL1 contacts also fall below the initial width estimates for V++ and V--. The full paths to CONN5 still give about 25 mV each at this test current. Review return pours and thermal reliefs separately. No routing rule was derived from these tests.

## Physical contact numbering

The [ADA-IO article](../../ctLab/0711%20modulbaukasten-291034.md) on p. 214 numbers PB0 as 1 and V++ as 32. The [AD16-8 and DA12-8 drawings](../../ctLab/0713%20komplementaeres-paar-291076.md) on pp. 204 and 206 number PB0 as 32 and V++ as 1. **Use physical contact numbers throughout KiCad.** Translate the ADA-IO article's slot position n to 33 − n once. The harness connects a1 to a1, b1 to b1 and so on. Never reverse a cable or a footprint to compensate.

The HARTING mounting drawing places the fixing holes closer to row b. With the component side facing up and PL1 on the left, the ADAC holes are on the right of each slot, placing contact 1 at the top. In the archived `Layout/board_bottom_ADAC.pdf`, the trace from PL1 pins 5 and 6 runs to that end. The DA12-8 component plot puts U2 at the left of the card. The leftmost signal runs to U2 pin 1 (CLK), while the rightmost runs to the positive supply filter R21. This agrees with the plug drilling diagram and `Layout/board_DA12-8.pdf`.

| DIN position, both rows | ADA-IO | Selected card functions |
| --- | --- | --- |
| 1, 2–3, 4 | V++, AGnd, V-- | Analogue supply and return |
| 5, 6 | PC0, PC1 | IO8-32 SCL, SDA |
| 7–9 | PC2–PC4 | Multiplexer address A–C |
| 10 | PC5 | DA12-8 U3 enable |
| 11, 12 | DGnd, AREF | Ground and optional reference |
| 13–20 | PA7–PA0 | IO8-32 ADC7–ADC0 |
| 21, 22 | Open | Unused |
| 23, 24 | DVcc, DGnd | Digital supply and return |
| 25–32 | PB7–PB0 | Includes SENSE at 25 and SCLK at 32 |

The analogue cards use AGnd at 11 and 24, joining the return domains when installed. Check the effect on R3 and the measurement return. Verify physical continuity on unpowered hardware before mating. [FPGA has different slot functions](../FPGA/README.md).

## DIN type B socket

The [supplied revision D drawing](../../datasheets/0902264X825222_100179617DRW031D.pdf) covers 09 02 264 6825 222. It applies to CONN1 through CONN5 here and CONN1 through CONN3 on [FPGA](../FPGA/README.md).

| Check | Drawing | KiCad footprint |
| --- | --- | --- |
| Contacts | 2 × 32, 2.54 mm pitch | 64, 2.54 mm pitch |
| First to last contact | 31 × 2.54 = 78.74 mm | 78.74 mm |
| Contact drill | 1.0 ± 0.1 mm | 1.0 mm |
| Mounting centers | 90 ± 0.1 mm | 90 mm |
| PCB mounting drill | 2.8 to 2.9 mm | 2.85 mm |
| Mounting axis from row b | 0.3 ± 0.1 mm | 2.54 − 2.24 = 0.30 mm |

The placement model uses a 94.8 × 8 mm flange, 11.5 mm overall housing height and 4.5 mm tails. The 84.95 × 5.95 mm mating housing steps back on row b at both ends. The 1.05 mm steps were measured from the drawing geometry and are approximate. All 64 openings follow the footprint coordinates. The drawing limits mating to HARTING DIN NFF connectors. The [09021646951 V2 plug](https://www.harting.com/en-US/p/DIN-Signal-B064MS-30C1-2-V2-09021646951) referenced by AD16-8, DA12-8 and IO8-32 still needs confirmation as a mating partner. Verify the pair before procurement. The reference links do not establish compatibility.
## Matching card model

The shared right-angle plug on IO8-32, AD16-8 and DA12-8 follows the [type B catalogue, page 01.11](../../datasheets/Harting-09021646951.pdf#page=3). Its recessed opening is 85.2 mm across row a and 83.1 mm across row b. The two 1.05 mm shoulders fill the corresponding steps in the socket profile. The model allows 0.125 mm nominal clearance per end. When facing the plug with the card components above the PCB, row b is above row a and contact 1 is on the right. All 64 pin axes match the corresponding socket openings. This comparison checks the model geometry only. The cavity height, pin tips and lead bends are illustrative.
