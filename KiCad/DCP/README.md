# DCP power stage

Source: c’t 20/2007 pp. 199–200, circuit and parts list. PL1 carries the regulated rails to DCG. PL6 carries collector, base, emitter, power return, SCL, SDA, PB2 and PB3 in that order. The pass transistor's return stays separate from AGnd on DCP. The unused C12 location is DNP.

See the [charging current and layout review](trace-current.md) for the transformer, FS2, RB3 and reservoir loop at 2 A output.

## Voltage limits

For a reservoir charged at the crest of a sinusoidal secondary, use Vpeak ≈ √2 × Vrms as a first check. Ignoring diode drops gives an upper estimate at a specified RMS voltage. The +10% column assumes proportional voltage scaling. Transformer regulation and transients require additional checking.

| Position | Article | RMS used | Peak | Peak at +10% | Schematic |
| --- | --- | ---: | ---: | ---: | --- |
| C9 | 1000 µF 16 V | 13 V unloaded | 18.4 V | 20.2 V | 25 V |
| C5, C6 | 470 µF 35 V | 23.5 V unloaded per half | 33.2 V | 36.6 V | 50 V |
| C16, C17 | 2200 µF 40 V in list, 50 V in drawing | 30 V rated | 42.4 V | 46.7 V | 63 V |

The external transformer’s actual unloaded voltage is unknown. A 40 V part already falls short at 30 V AC. The 63 V choice leaves room for higher unloaded voltage. Confirm ripple current, dimensions and temperature before assembly. At 50 Hz and 2 A, the two 2200 µF capacitors give a first-order ripple of 2 A / (100 Hz × 0.0044 F) ≈ 4.55 V peak to peak.

**Unresolved at high line.** The 36.6 V estimate exceeds the magnitude of the 35 V absolute input limits of [U1](https://www.st.com/resource/en/datasheet/l78.pdf#page=4) and [U2](https://www.st.com/resource/en/datasheet/l79.pdf#page=4). The larger capacitors only address their own voltage ratings. Check transformer regulation, minimum load, startup and dissipation. A first screening limit for a replacement is 35 / (1.1 × √2) ≈ 22.5 V unloaded per half at nominal mains, before design margin. Check the raw rail against the fan and relay limits too.

## Assembly differences and checks

- The [HAHN catalogue](https://www.annapol.eu/documents/cddf32c2cf114f74ebbd7040877865ea/Hahn-D.pdf) gives TR1 BV EI 422 1281 on PDF page 35 and TR2 BV EI 303 2018 on page 22. TR1 uses the drawing's parallel dual 9 V EI42 option with a 6 VA example in place of 5 VA. TR2 uses series secondaries with 7 and 9 joined. Pad numbers follow the manufacturer. The single-secondary EI38 alternative requires a different footprint.
- PL2 and PL3 use 7.5 mm pitch in place of 5 mm. C1 uses a [Y1 family](https://www.vishay.com/docs/28537/vy1series.pdf) part with wider spacing. RB3 uses the [GBU6D](https://www.vishay.com/docs/88615/gbu6a.pdf) bridge option. Confirm the mechanical fit and polarity. PL4 and PL7 are unnumbered in the drawing and follow top-to-bottom order.
- SW1 and SW2 select different transformer taps. Both normally open contacts feed the same fuse. Closing both shorts the winding segment upstream of FS2. [SwitchRelais](../../Firmware/DCG/DCG.pas) requests a 10 ms break. Verify actual [relay](https://cdn.findernet.com/app/uploads/S41DE.pdf) release with the flyback diodes, bounce and fault behaviour. Firmware delay alone cannot guard against a welded contact.
- Keep the design out of service pending independent mains, protection, isolation, switching and thermal review. PL1 moves to the top edge to accommodate the wider terminals. PL4 pin 1 is at the top. On PL7 the lower terminal is pin 1 (positive) and the upper terminal is pin 2 (return). Verify polarity against the wiring before assembly.

## Routing review

The [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) includes the DCP top and bottom copper plots. The primary connections stay at the left. The PL4 tap conductors run along the lower edge. The bridge and reservoir loop is on the right. C1 moved 6.35 mm toward the top edge to increase the gap to FS1. The PL4 pin 1 path bends farther from TR1 pin 5. Check all distances, layer crossings, terminal and fuse hardware and the underside of the transformers before release.

The [charging loop estimates](trace-current.md) include large voltage-drop and thermal warnings. The external transformer, fuse and load assumptions require confirmation before any power testing.
