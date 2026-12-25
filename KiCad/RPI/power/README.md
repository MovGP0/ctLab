# RPI and EFP conductor checks

**The original RPI feed to the ESP32 panel exceeded 50 mV.** The updated layout uses 2.00 mm on the rear shared 5 V route through PL2 and U3, 1.60 mm on the front from U3 to FS2, and 1.50 mm from FS2 to PL1. The route near PL2 is shorter. The Pi feed, GPIOs, mains section and EFP PCB did not need width changes under the cases below.

| Carrier copper from PS1 to PL1, excluding the fuse | Before | Widened |
| --- | ---: | ---: |
| 0.75 A panel only, ignoring other branch loads | 51.22 mV | 34.38 mV |
| 0.75 A panel, 15 mA loop and 5 mA receiver | 51.92 mV | 34.86 mV |
| 0.75 A panel and full 100 mA host allowance | 55.74 mV | 37.35 mV |
| Shared feed copper loss at full allowance | 45.62 mW | 30.51 mW |

The first row adds the two isolated [branch checks](../../trace-widths/routed.csv). The other rows use RSpice currents on the actual branches. With the full allowance, 850 mA flows before PL2, 835 mA after the LED tap and 750 mA after U3. The extra 80 mA at U3 is a conservative reserve placed at the far end of the shared feed. It is not expected 6N137 consumption. The 5 mA comparison comes from the [6N137 table](../../../datasheets/6N137.pdf#page=3) under its stated test conditions.

## Power budget

The [Pi 3B and 3B+ host case](supply.csv) draws 2.5 A at J8 plus 20 mA for the loop and receiver, or 12.60 W at 5 V. The largest positive copper drop to the Pi is 7.09 mV and the return adds 4.33 mV. EFP is disconnected. The Pi 4B and 5 cases hold the Pi at 3 A. The 5 V source delivers 15.10 W with the host and loop alone, 18.85 W with a 750 mA panel and 19.25 W with the full host reserve. These are imposed DC loads. The figures exclude converter losses and do not predict software, radio or USB activity.

| Full allowance | Drop per conductor | Copper loss |
| --- | ---: | ---: |
| RPI positive to J8, two 5 V pins | 8.51 mV maximum | 24.72 mW |
| RPI shared positive to PL1 | 37.35 mV | 30.51 mW including the two taps |
| RPI ground plane | 5.56 mV maximum at J8, 11.64 mV at PL1 | 25.15 mW total |
| Each 289.08 mm panel power lead | 20.38 mV | 15.29 mW |
| EFP positive from PL1 to U1, excluding D1 | 38.43 mV | 28.82 mW |
| EFP ground plane | 0.96 mV | 0.72 mW |

The two boards dissipate about 110 mW in the modeled supply copper. The wire pair adds 30.57 mW. The 50 mV screen applies to each board's continuous supply conductor, summed across components, and to each separate lead. It does not cover the complete loop. The model uses 0.205 mm² copper per lead and the [SolidCraft centreline](../../../Mechanical/RPI/README.md). Actual stranded-wire resistance, contact tails and extra length depend on the assembly.

**Check the Feather input voltage under load.** The complete positive copper path including one wire drops 96.16 mV. Its return adds 32.98 mV. The [FS2 nominal cold resistance](../../../datasheets/Littelfuse-372.pdf#page=2) of 79 mΩ adds 59.25 mV and dissipates 44.44 mW. Four [XH connections](../../../datasheets/JST-XH.pdf) at 10 mΩ each add 30 mV. With an illustrative 0.40 V [D1](../../../datasheets/SS34.pdf) drop (0.30 W), 5.00 V at PS1 leaves about **4.38 V** at the EFP module pads. At 4.80 V the same constant-current calculation gives 4.18 V. These estimates omit the Feather socket, hot fuse resistance and dynamic supply sag. Confirm start-up, Wi-Fi peaks, regulator headroom and temperature. The existing [mains review hold](../README.md#power-and-safety-review) remains in force.

## What was calculated

- [Power segments](segments.csv) list board-file coordinates, layer, width, branch current, resistance, voltage drop and loss. Each segment has R = ρL/(wt), V = IR and P = I²R. Use 35 µm finished copper at 50 °C, from 40 °C local ambient plus 10 °C rise. The external IPC-2221 estimate uses I = 0.048 × ΔT^0.44 × A^0.725 with A in square mils. See [TI equation 7](https://www.ti.com/lit/ug/tiducs7/tiducs7.pdf#page=9) and [IPC on thermal limitations](https://www.ipc.org/system/files/technical_resource/E7%26S22_03.pdf). Segment flags check heating. Supply flags also check total drop per conductor.
- RSpice solves separate front and back resistors, joined at plated terminals. Two assumed 10 mΩ socket contacts split the Pi load approximately 1.53 A and 1.47 A. The single-pin case tests all 3 A through J8 pin 4. It does not qualify one contact to carry 3 A. Pads, barrels, overlapping copper, thermal coupling and current crowding are approximations. The printed copper widths are checked independently of fuse and contact ratings.
- [Ground returns](returns.csv) use the saved filled polygons on both layers, a square resistor grid and equipotential pad and via disks. Each grid edge has resistance ρ/t. A sparse solver injects the loads at the return pads, sharing the Pi load equally across its eight contacts. It checks dissipation against injected current times pad voltage. At full allowance the RPI panel return changes from 11.89 to 11.64 mV when pitch changes from 0.20 to 0.125 mm. This estimates DC drop and loss. It does not certify local heating in plane necks or vias.
- [Signal and primary paths](signals.csv) use independent RSpice fixtures from [rpi-loads.sp](../../trace-widths/rpi-loads.sp). Each PL4 signal gets a DC case and an illustrative 1 MHz transition case with 10 ns edges, 100 Ω source and 100 pF load. The DC cases use [Pi pull-ups](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) on GPIO2/3 and a hypothetical 1 kΩ load elsewhere. The largest PL4 drop is 0.69 mV and the largest loss is 0.36 µW per trace. These are copper comparisons, not pin drive limits or a cable timing simulation. The actual add-on is unspecified.
- Other checks use 3.3 mA across the UART series paths, the 10 kΩ and 2.2 kΩ pull-ups, 5 mA on the 3.3 V logic feed, 15 mA per Opto-Bus loop and all three encoder pulls closed. The AC feed uses the [module's 0.7 A input figure](../../../datasheets/HLK-30M05.pdf#page=4) as a DC comparison. The X2 and bleeder branches use 230 V RMS at 50 Hz. The simulation excludes rectifier pulses, inrush, surge, faults, insulation and protection coordination.

## Reproduce

Use Python 3.12 with NumPy, SciPy and Shapely 2.1 or later, KiCad 10 and RSpice. Refill and save the zones before recalculating. Run from the repository root.

```powershell
py KiCad/trace-widths/rpi_power.py --rspice D:/GitHub/RSpice/target/debug/rspice.exe
py KiCad/trace-widths/routed.py
py -m unittest discover -s KiCad/trace-widths
```

The [solver](../../trace-widths/rpi_power.py) accepts `--out` for a separate results directory and `--carrier` for another RPI.kicad_pcb with its project file alongside. The original comparison used the narrower layout before the width correction. Rerun after changing pads, copper, wire length, loading or parts.
