# PS3-2 · Raw supply and 12 V relay pickup

**The 6 V transformer option does not establish reliable pickup of the specified 12 V relays.** The [example harness](../ctLab.kicad_sch) connects PS3-2 PL1 to DDS and PL2 to DIV. Pins 1–2 carry DVgl+ from the rectifier reservoir, ahead of the LM2940. Increasing [C19 or C20](lm2940.md) cannot fix this margin.

| Board | Raw rail loads | Coil voltage needed to cover the specified pickup limit at 23 °C |
| --- | --- | ---: |
| [DDS](../DDS/DDS.kicad_sch) | SW1, [G5V-1](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5v_1.pdf) | 80% × 12 V = 9.6 V |
| DDS | SW2 and SW3, [G5V-2](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5v_2.pdf#page=2) | 75% × 12 V = 9.0 V |
| [DIV](../DIV/DIV.kicad_sch) and [DIV-LM399](../DIV-LM399/DIV-LM399.kicad_sch) | SW2–SW6, G5V-2 | 9.0 V |

The quoted percentages are maximum operate thresholds. Some samples may pick up at lower voltages. These are standard coils. The DIV 5 V reed relays use a different supply.

For one secondary, a full-wave bridge and the relevant 1000 µF reservoir (C9 or C10), the approximate minimum coil voltage is

$$
V_{\rm coil,min}\approx\sqrt{2}\,V_{\rm sec,rms}-2V_F
-\frac{I_{\rm raw}}{2f_{\rm line}C_{\rm res}}-V_{\rm driver}.
$$

Use the loaded secondary voltage and include regulator input current, quiescent current and raw loads in $I_{\rm raw}$. At exactly 6 V RMS the ideal peak is 8.49 V before any losses. Even at 7.5 V RMS the ideal peak is 10.61 V. For illustration, two 0.7 V diode drops leave 9.21 V, and 100 mA total at 50 Hz adds roughly 1 V peak-to-peak ripple. Driver losses reduce the coil voltage further.

The secondary voltage varies with load and line. The [BLOCK FL 6/6](https://www.block.eu/fileadmin/2c9ee4878d2a45ce018d323c9ed33421.Datenblatt_FL_6_6.pdf) and [HAHN BV EI 382 1186](https://www.annapol.eu/documents/cddf32c2cf114f74ebbd7040877865ea/Hahn-D.pdf#page=31) need separate checks. A successful light-load test does not establish worst-case operation.

The schematics retain the article populations. Before selecting a different coil or supply, verify pickup and maximum coil voltage at both line extremes, the actual load combinations, driver voltage drops, regulator dissipation and reservoir voltage ratings. This calculation does not qualify either supply for construction.
