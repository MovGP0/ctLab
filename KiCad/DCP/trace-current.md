# DCP charging current at 2 A output

**Review before fabrication.** The [article](../../ctLab/0720%20kraftverstaerker-291248.md) gives a 2 × 15 V, 2.5 A transformer as an example for a 30 V, 2 A DCG. The [DCP design](README.md) has a T 3.15 A fuse at FS2. A capacitor input draws pulses near each voltage crest. In the 30 V cases below, the secondary and FS2 carry **3.39–4.22 A RMS** for 2 A average rectified current. This exceeds both markings. The result depends on the transformer and duty cycle. It cannot establish fuse operation or the continuous rating of the assembly.

## RSpice conditions

The [secondary model](../trace-widths/bridge.sp) selects either PL4.2 via SW2 or PL4.1 via SW1, with PL4.3 common. It uses a 50 Hz sine, 1.6 V total bridge drop, 20 mΩ conducting resistance and 4,400 µF for C16 and C17 together. The load approaches a constant 2 A above 2 V. The source resistances are illustrative values for the active loop. They have not been measured. Each tap is evaluated separately.

The simulation runs for 160 ms with a maximum step of 25 µs. Integrating the final 40 ms gives 2 A average rectified current and near-zero average bank current. For a constant load, the bank ripple current is approximately √(Irect,rms² − Iload²). The values below are for the whole bank. Current sharing depends on capacitor ESR and layout.

| Tap, V RMS | Source, Ω | Secondary RMS, A | Steady peak, A | Bank RMS, A |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 0.3 | 3.74 | 8.81 | 3.16 |
| 15 | 0.6 | 3.37 | 7.12 | 2.71 |
| 15 | 1.2 | 3.01 | 5.69 | 2.25 |
| 30 | 0.3 | 4.22 | 11.21 | 3.72 |
| 30 | 0.6 | 3.80 | 9.03 | 3.23 |
| 30 | 1.2 | 3.39 | 7.21 | 2.74 |

The [raw results](../trace-widths/bridges.csv) also include peaks for a zero-crossing start with an empty bank. This simplified start cannot bound inrush at arbitrary phase or during tap changes. The model omits leakage inductance, transformer saturation, regulation, capacitor ESR and the DCG control loop. Output voltage compliance also needs checking.

## Placement consequences

With [35 µm copper, 10 °C rise and 50 mV per conductor](../trace-widths/README.md), the estimated 167.15 mm PL4.1 to SW1.14 path at 30 V and 0.6 Ω needs 1.89 mm for heating and 16.63 mm for peak drop. Rounding up gives 16.65 mm and approximately 80 mW average copper loss. At 0.3 Ω the peak rises to 11.21 A. The [branch estimates](../trace-widths/branches.csv) then give these widths.

| Segment | Estimated length, mm | Width, mm |
| --- | ---: | ---: |
| PL4.1 to SW1.14 | 167.15 | 20.65 |
| SW1.11 to FS2.1 | 28.83 | 3.60 |
| FS2.2 to RB3.2 | 70.72 | 8.75 |
| PL4.3 to RB3.3 | 153.53 | 18.95 |
| RB3.1 to C16.1 | 86.68 | 10.70 |
| RB3.4 to C16.2 | 115.10 | 14.25 |

A uniform 3 mm strip at that peak can run about 24.3 mm before reaching 50 mV, using L = V × width × thickness / (ρ × Ipeak). Shorten the charging loop by grouping PL4, SW1, SW2, FS2, RB3 and the bank. Consider pours and check the narrowest sections at pads. Preserve isolation and heatsink clearance. Take the pass path and return from the reservoir terminals to keep charging pulses out of the DC output path.

Before deciding on placement or protection, obtain actual winding resistance, regulation, leakage, tap duty and loaded waveforms. Check temperature, secondary current, relay and bridge ratings, capacitor ripple ratings and the fuse time-current and surge characteristics. Keep the existing fuse value pending protection review.

## Routed copper

The following estimates use the explicit segment lengths in the routed board and the 30 V, 0.3 Ω simulation. For each conductor the estimated peak drop is Ipeak × R and the mean loss is Irms² × R, with R = ρ × Σ(length / width) / thickness. All six paths exceed 50 mV in this case. The calculated widths are advisory.

| Path | Length (mm) | Narrowest width (mm) | Peak drop (mV) | Mean loss (mW) |
| --- | ---: | ---: | ---: | ---: |
| PL4.1 to SW1.14 | 149.81–157.31 | 1.75 | 528–555 | 841–883 |
| SW1.11 to FS2.1 | 18.66–31.16 | 1.75 | 66–110 | 105–175 |
| FS2.2 to RB3.2 | 52.99–57.99 | 1.75–2.00 | 164–181 | 260–288 |
| PL4.3 to RB3.3 | 127.61 | 1.75 | 450 | 716 |
| RB3.1 to C16.1 | 66.50 | 2.00 | 205 | 327 |
| RB3.4 to C16.2 | 93.09 | 2.00 | 287 | 457 |

The first three rows span the alternative holes for the relay and fuse contacts. Each combination carries the full simulated current in its own calculation. The ranges use the shortest connected segment path between each pair of holes. They exclude contact resistance, parallel current sharing and the actual lead geometry. The [automated report](../trace-widths/routed.csv) marks these cases for duplicate-pad review. The last three rows come directly from that report and also exceed the thermal estimate. Resolve the supply, fuse and charging-loop limits before operation.
