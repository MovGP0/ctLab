# ADA-IO backplane

The [unrouted layout](ADA-IO.kicad_pcb) follows the ADAC silk and drill positions in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The 160 × 100 mm outline uses a 5 mil placement grid and five slots on 900 mil centers (22.86 mm). Check the first and last contact numbers and compare a mating card before routing. Card and backplane drawings number the mating faces in opposite directions.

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
