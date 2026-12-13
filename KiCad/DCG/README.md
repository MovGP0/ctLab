# DCG programmable supply

The [DCG-FIX shield](../DCG-FIX/README.md) fits the same two socket positions on both layouts. Relative to the upper left of the host, U10 pin 1 is at (3005, 1425) mil and U13 pin 1 at (4005, 2125) mil. The 1200 × 1300 mil shield starts at (2905, 1325) mil. All 14 pad centers match by pin number. Select sockets that provide clearance over U11 and the horizontal components underneath, including trimmed solder tails. Verify the assembled height and run the PL1 wire to U6 pin 2 before powering the retrofit.

[DCG](DCG.kicad_pro) uses the 16-bit converters. [DCG-12](../DCG-12/DCG-12.kicad_pro) uses a 12-bit DAC and the AVR's 10-bit ADC. Both retain the DCG designators from c’t 19/2007 pp. 214–216. The roots contain the converters and scaling parts that change between versions. Use KiCad's hierarchy navigator to edit the shared functions.

| Sheet | Functions |
|---|---|
| [Controller](../shared/DCG/Controller.kicad_sch) | ATmega32, clock, address, PM8, ISP, logic filtering |
| [Setpoints](../shared/DCG/Setpoints.kicad_sch) | DG413 sample and hold, LF412 buffers and readback routing |
| [Voltage](../shared/DCG/Voltage.kicad_sch) | Kelvin sensing, voltage loop and range switching |
| [Current](../shared/DCG/Current.kicad_sch) | Shunts, multiplexer, sensing, current control and mode flag |
| [Output](../shared/DCG/Output.kicad_sch) | Driver, output protection, optional pass transistor, PL6 and PL7 |
| [PowerInput](../shared/PowerInput.kicad_sch) and [OptoBus](../shared/OptoBus.kicad_sch) | PL1 and the serial chain. Pins 1 and 2 of PL1 have no load here. |

## Conversion and range check

| Quantity | DCG | DCG-12 |
|---|---:|---:|
| DAC and reference | [LTC1655](https://www.analog.com/media/en/technical-documentation/data-sheets/16555lf.pdf), external 2.5 V | [LTC1257](https://www.analog.com/media/en/technical-documentation/data-sheets/1257fc.pdf), internal 2.048 V |
| Nominal DAC span | 5 V | 2.048 V |
| Upper range gain, 1 + R17/R18 | 1 + 20/10 = 3 | 1 + 30/7.5 = 5 |
| Current command fraction, R33/(R33 + R34) | 1/4 | 1/2 |
| Current command span | 1.25 V | 1.024 V |
| Voltage divider, Q1 off / on | 1/2 and 1/6 | 1 and 1/5 |

The 16-bit divider uses 30 kΩ below the tap with Q1 off and 30 kΩ ∥ 7.5 kΩ = 6 kΩ with Q1 on. Both feed through R24 (30 kΩ). The 12-bit assembly omits R12. U5 senses one third of the terminal difference in both versions. These are ideal gains. Supply headroom, DAC output swing, shunt dissipation and the pass transistor constrain achievable output. Check the options and calibration against [DCG.pas](../../Firmware/DCG/DCG.pas).

## Compensation and source differences

The follow-up in c’t 20/2007 p. 200 reports voltage spikes on leaving current regulation. The default assembly adopts the main [SEGOR DCG kit list](https://www.segor.de/INFO/ct-lab/baugruppe-dcg.shtml) corrections. For the optional [DCG-FIX daughterboard](../DCG-FIX/README.md), select the matching `Retrofit` or `Feb2008` host BOM. Both DCG projects offer these choices. The U10 and U13 positions take the daughterboard in place of the two original ICs.

| Location | Printed | Captured |
|---|---:|---:|
| R25 and R40 | 1 kΩ | 10 kΩ |
| R41 | 1.8 kΩ | 18 kΩ |
| R52 | 2.2 kΩ | 1.8 kΩ |
| C12 | 2.2 nF | 120 pF |
| C24 | 220 pF | 470 pF |
| Across Out+ and Out− | additional capacitor absent | C32, 10 µF 50 V |

For the two series compensation branches, the impedance transition 1/(2πRC) moves from 72.3 to 132.6 kHz for R25/C12 and from 723 to 33.9 kHz for R40/C24. R40/R41 stays at 0.556. With R49 = 1 kΩ and R56 = 0.47 Ω, a simple 0.6 V base threshold for Q7 gives I ≈ 0.6(1 + R52/R49)/R56, or 4.09 A before and 3.57 A after. This estimate ignores temperature, base loading and dynamics. It is not a continuous current rating. A 100 mA excess lasting 10 µs raises an ideal 10 µF capacitor by 0.10 V. Verify loop stability and transition peaks with the actual load, cables and output capacitor.

- R5 follows the 2.7 kΩ receiver pull-up on p. 214. At 5 V, an ideal low sinks 1.85 mA versus 2.27 mA for the parts list's 2.2 kΩ. Check the received waveform at the intended baud rate.
- L1 follows the article's 10 µH. The former drawing showed 16 µH. C16, C21 and C26 follow the parts list's 50 V rating. R45 is a single bussed four-resistor SIP.
- U9B is the second half of U9. The former U16B label split this dual amplifier across packages. The new capture also separates voltage feedback from the LED and current-limit path, returns the receiver output to PD0, supplies R47 from DVcc, connects the positive sense terminal and joins all four MOSFET drains to Out−. R29 pulls PC7 low at reset.
- Fit one pass transistor. With DCP.Q12 installed, leave DCG.Q12 empty. PL6 pins 1–3 carry collector supply, base and emitter, pin 4 is AGnd and pins 5–8 carry SCL, SDA, PB2 and PB3. For standalone operation use the local BD243C option with the appropriate external supply and cooling.

## Routing review

Both projects follow `Layout/board_top_DCG2.pdf` and `Layout/board_bottom_DCG2.pdf` from the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The routing preserves the DCG-FIX socket alignment. The two versions differ around the converters and controller. DCG-12 includes a second digital ground pour and a ground via near U2 pin 39.

The 2 mm emitter path runs through the Q12 plated hole to R56 even when the transistor is omitted. For the [R57 case](../trace-widths/routed.csv), the estimated PL6.3 to R56.1 drop is 19.87 mV and R56.2 to PL7.1 is 21.94 mV. Check the return separately. Review PL7 sense pickup, current-limit stability, output noise and the shield's physical clearance on hardware.
