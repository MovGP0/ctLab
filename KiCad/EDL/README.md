# EDL assembly and checks

The [routed main board](EDL.kicad_pcb) follows the 160 × 100 mm portion of the EDL3 drawing. The separate adapter strip and external power module are outside this schematic. Q3 through Q6 share a mounting axis on 500 mil centers. Check the SK451 cross-section, insulating hardware, tab positions and copper clearance against the actual heatsink. The alternative SO8 converter U5 has a separate position on the back near U4 to keep its pads clear of the DIP drills.

The controller follows c’t 12/2008, p. 178. The analogue stage is on p. 179, with assembly notes and parts list on pp. 180–181.

## R69 and C24

The circuit labels R69 as 2.2 Ω, the parts list as 10 Ω. The schematic uses **2.2 Ω**. R69 and C24 (330 nF) form a series branch across PL11, while R67 shunts L2 between the input and the drains. The RC corner is 1/(2π R69 C24), about 219 kHz at 2.2 Ω and 48 kHz at 10 Ω. At high frequency the smaller resistor draws more transient current.

The [RSpice test](r69.sp) compares a 12 V ideal source behind 100 mΩ and 1 µH of assumed wiring with a 1 A load pulse and 100 ns edges. Run `rspice run KiCad/EDL/r69.sp` from the repository root.

| R69 | Minimum at turn-on | Maximum at turn-off |
|---|---:|---:|
| 2.2 Ω | 9.89 V | 14.01 V |
| 10 Ω | 5.59 V | 18.31 V |

The smaller value reduces the excursions for these assumptions. For the simplified source inductance and C24, critical series resistance is 2√(L/C) = 3.48 Ω including source resistance. Cable inductance changes that result. The imposed load excludes the MOSFETs, feedback and source control loops. Check ringing and pulse dissipation with the actual cables and source.

L2 uses [5RCC-4R7M-00](https://fastrongroup.com/wp-content/uploads/2026/07/5RCC.pdf), 4.7 µH ±20%, 5 A. The specified 5 µH lies in the tolerance interval. With 1 Ω in parallel, equal magnitudes occur at R/(2πL) ≈ 34 kHz versus 32 kHz for 5 µH. Verify lead orientation and cooling before assembly.

## Selection and calibration

- Fit **one** [LTC8043](https://www.analog.com/media/en/technical-documentation/data-sheets/8043fs.pdf). U4 is DIP by default. The SO8 variant fits U5 on the same eight nets. The article also allows MAX543 in DIP. Its surface-mount version needs an adapter.
- U14 uses the [LM75B pinout](https://www.ti.com/lit/ds/symlink/lm75b.pdf) with A0 high and A1/A2 low, giving seven-bit address 0x49. Confirm OS polarity and fan startup current with firmware. R55 supplies about (5 − 0.7)/2700 = 1.59 mA of base drive.
- C8 uses the drawing's 220 nF in parallel with C11. The parts list says 100 nF. The nominal total changes from 47.10 to 47.22 µF, a 0.25% increase. High-frequency bypass still depends on placement. C9, C12 and C18 use the parts list's higher voltage ratings.
- U12 sees 100 kΩ / (680 + 220 + 100) kΩ = 0.1 of the sensed voltage. Q1 selects unity or approximately ×4, so a 2.5 V ADC span corresponds to 25 V or 6.25 V at the input.
- U13 has gain 1 + 18 kΩ / 2 kΩ = 10. For the four shunts 0.1, 1, 10 and 100 Ω, the ideal currents at 2.5 V on TP2 are 2.5 A, 250 mA, 25 mA and 2.5 mA. These figures describe measurement scaling. MOSFET DC safe operating area, source limits and heatsinking constrain usable loads.
- Fit ferrite sleeves directly on the source leads of Q3 and Q4 per p. 180. The assembly fields carry this instruction. The sleeves use the transistor leads and require no extra board pads. The drawing also depicts beads on Q5–Q7. Check those positions on the physical assembly.
- Bring PL11.2 and PL11.3 to the respective positive and negative input terminals for Kelvin sensing. R56 separates the load return from AGnd. PL9 exposes the highest-current gate drive, drain bus and shunt node.

## Routing review

The EDL3 top and bottom plots in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) guide the digital, measurement and power sections. The front collector bus for Q3–Q6 uses 2 mm copper. Check current sharing, L2, the shunt taps, voltage sensing and the load return on the assembled unit. The trace estimates do not establish safe dissipation for the transistors or heatsink.
