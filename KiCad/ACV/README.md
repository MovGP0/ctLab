# ACV stereo preamplifier

See c’t 26/2007, p. 210 for the circuit and pp. 214–215 for the two parts lists. Open [ACV](ACV.kicad_pro) for the controller, RMS converters and ADC192 interface. Open [ACV-MANUAL](../ACV-MANUAL/ACV-MANUAL.kicad_pro) for the panel switch and DC/DC converter. Each project exports its own BOM.

The [Range sheet](../shared/ACV/Range.kicad_sch) contains the relay driver, control pull-downs, PL2 and common rail filtering. The [Stereo sheet](../shared/ACV/Stereo.kicad_sch) contains both signal paths and the two RMS taps. The manual parts list retains C17 and C14. Their output pins are intentionally open at the manual sheet boundary. Edit shared circuitry through either project and check both exports afterwards.

## Supply choices

**Use one supply only.** The controller board takes power from PL1 and retains the two 1,000 µF reservoirs. PL2 shares the 5 V rail. The manual board takes power from PL2 and generates the analogue rails locally. R10 links AGnd to DGnd, so the finished board has a common return.

The article specifies a generic 2 W converter. The selected [TRACO TBA 2-0522, pp. 1–3](https://www.tracopower.com/sites/default/files/products/datasheets/tba2_datasheet.pdf) uses pins 1, 2, 4, 5 and 6 for +5 V, return, −12 V, common and +12 V. Match these physical pins if substituting another part. Its limit is **220 µF per output**. Count all downstream capacitors conservatively, even behind the 10 Ω resistors.

| Per rail | Article | Manual |
|---|---:|---:|
| C19 or C21 | 1,000 µF | 100 µF |
| Including 4.7 µF and two 100 nF capacitors | 1,004.9 µF | 104.9 µF |
| At +20% combined tolerance | 1,205.9 µF | 125.9 µF |

At 20 mA per rail, each 10 Ω resistor drops 0.20 V and dissipates 4 mW. The nominal RC corner with 104.9 µF is 152 Hz. A 10 mA increase lasting 1 ms removes 10 µC, corresponding to 95 mV droop if the converter supplies none of the increment. These are design examples. Measure startup, ripple, rail balance and the minimum load before assembly approval. Check lead fit for the smaller capacitors on the common 5 mm pitch.

For C7 use 22 µF with ESR below 0.1 Ω as recommended by TRACO, for example [Panasonic 32SEPF22M, 35 mΩ](https://industrial.panasonic.com/cdbs/www-data/pdf/AAB8000/AAB8000COL87.pdf#page=59). The article shows 10 µF. C13 and C18 use the parts list's 25 V rating. The drawing shows 50 V.

The article's 200 mA input annotation needs a load check. Both [HE721C0500 coils](https://media.digikey.com/pdf/Data%20Sheets/Hamlin%20PDFs/HE700%20Series.pdf) use about 2 × 5 V / 200 Ω = 50 mA. At 82% nominal efficiency, 150 mA left on PL2 gives about 0.615 W, or 25.6 mA per rail for balanced ±12 V loads before other losses. At full rated output the converter alone needs about 468 mA. Check the actual 5 V current with the attenuator engaged.

## Gain and wiring checks

S1 is a [Lorlin CK1049](https://www.mantech.co.za/Datasheets/Products/CK-SERIES_LORLIN.pdf) on the panel, excluded from the ACV PCB. Set its stop to eight positions. Wire common A (symbol pin 13) to PL8.1. The digital version drives the same four control lines through D11–D14. D1–D15 use [1N4148](https://www.vishay.com/docs/81857/1n4148.pdf) as a small-signal diode substitution for the printed 1N4848. Confirm the substitute when sourcing parts.

| S1 | PL8 pin | A3…A0 | Nominal gain |
|---:|---:|:---:|---:|
| 1 | 2 | 1000 | −20 dB |
| 2 | 3 | 1001 | −10 dB |
| 3 | open | 0000 | 0 dB |
| 4 | 4 | 0001 | +10 dB |
| 5 | 5 | 0100 | +20 dB |
| 6 | 6 | 0101 | +30 dB |
| 7 | 7 | 0110 | +40 dB |
| 8 | 8 | 0111 | +50 dB |

A3 selects the 100 kΩ / 1 MΩ input divider. The estimated compensation is 220 pF × 100 kΩ / 900 kΩ = 24.4 pF. The selected 6–30 pF trimmer includes that point within the article's 2–30 pF range. Adjust C37 and C38 with a 1 kHz square wave. With 10 kΩ gain pots, −10 dB end attenuation requires 10 kΩ / (√10 − 1) = 4.625 kΩ below each pot. Start R58 and R59 near 725 Ω above the fixed 3.9 kΩ, then calibrate with the actual pots.

A2 selects feedback gain 1 or 10 through the [DG419](https://www.vishay.com/docs/70051/dg417.pdf). U5 selects the second stage's 1, 1 + 11/5.1, 10 or 1 + 11/0.36. The parts lists specify 2.2 µF for C24/C26 while the drawing shows 1 µF. With 220 kΩ and negligible source impedance the corner 1/(2πRC) moves from 0.72 Hz to 0.33 Hz. Both channels use 2.2 µF.

## Drawing discrepancies

- The upper right-channel RMS circuit U3 drives PC3 (labelled AC_L in the article), and U4 on the left channel drives PC2 (AC_R). This preserves the drawing. Confirm firmware channel order with a single-channel signal.
- PL7 pin 1 appears open on p. 210. It connects to PB3/MOSI for in-system programming. C6 follows the 100 nF AREF bypass in the drawing. The digital parts list omits C6 and lists L2 even though the converter is absent. L2 is fitted only in Manual.
- PL11 and PL12 are alternatives to the two onboard potentiometers. Fit one control per channel. PL9 pin 1 is right, pins 2 and 3 are analogue return and pin 4 is left.

## Panel placement

Both routed boards share the RCA jack and control axes. The local PC-16 and RCJ-01X silkscreens stop at the board-mounted portion of each part. Their fabrication outlines and STEP models retain the projections through the panel. Check panel thickness, shaft reach and the RCA plug clearance against the enclosure.

## Routing review

Both layouts use the two `ACV3` copper plots from the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The controller layout includes the RMS stages and ADC interface. The manual layout uses the same panel positions and analogue sections with its own control and supply routing. Check channel separation, guard clearances and hum with both inputs terminated.

The [width report](../trace-widths/routed.csv) flags the DVcc feeds to U9 pin 5. The narrowest section is 0.625 mm against a 0.65 mm estimate. The Rlogic case gives 48.33 mV from PL1 pin 13 or 34.81 mV from L2 pin 1 on Manual. These are separate conductor estimates. Include the return when checking rail margin.
