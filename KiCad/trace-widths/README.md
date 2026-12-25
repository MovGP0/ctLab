# Trace current and copper loss

These are advisory estimates for 31 layout files, including both assemblies of one DIV board. They use **35 µm finished outer copper**, **10 °C permitted rise** and **50 mV peak drop per conductor**. The assumed local air temperature is 40 °C. Both supply and return consume part of a circuit's voltage budget. A 50 mV allowance on each can cost 100 mV around the loop. The KiCad width rules remain unchanged.

## Routed copper

[routed.csv](routed.csv) compares the routed layouts to the estimates. Filter the result column for “below estimated width”, “thermal” or “drop”. A short narrow section can trigger the first warning even if the whole path meets the voltage budget. See [ACV and Manual](../ACV/README.md#routing-review), [ADA-IO](../ADA-IO/README.md), [both DIV assemblies](../DIV/README.md) and the [DCP charging loop](../DCP/trace-current.md#routed-copper) for the flagged paths. No calculated width changes the board or the KiCad DRC settings.

For each simulated branch and 100 mA comparison on a board with tracks, [routed.py](routed.py) follows the shortest connected segment path between the stated pad centers. It adds ρ × length / (width × thickness) for every segment and checks the narrowest section for heating. The layer can change at a plated pad. This approximation neglects pad and barrel resistance, current sharing and alternate paths. Open paths and nets with zones, vias, arcs or ambiguous pad choices are marked for separate review. Use KiCad DRC for connectivity. The 100 mA probe remains hypothetical.

Across 31 files the report contains 2,227 cases. Of these, 1,552 fall within the estimates and 36 trigger width warnings. Of the 36 warnings, 26 also exceed 50 mV and seven exceed the temperature-rise estimate. The remaining 639 cases require separate review. Of those, 614 involve zones, vias or arcs and 25 have multiple pads for one pin. These counts include both DIV populations and multiple load cases for the same conductors.

The [Pi host](../RPI/README.md) uses a 3 A GPIO feed case at each 5 V pin separately. The [Feather](../EFP/README.md) and [Waveshare](../EFP-C6/README.md) panel alternatives each use a 0.75 A allowance. The primary 0.7 A DC check only compares copper loss at the original RPI design reference current. It does not model rectifier pulses, inrush, short circuits, fusing or insulation. The [RPI and EFP circuit report](../RPI/power/README.md) adds simultaneous loads, parallel tracks, a two-layer return-plane model, cable losses and GPIO switching cases. It compares the original and widened carrier feed.

The [RPIF supply comparison](../RPIF/README.md#rspice-and-return-planes) covers both possible sources on the same board and three dedicated alternatives. R and M cases are mutually exclusive. The [8 HP layout](../RPI8/README.md#copper-checks) adds four width advisories where the paired 5 V tracks enter J8. The routed network calculation includes both layers.

## Read the results

- [nets.csv](nets.csv) lists every named PCB net and its pads. For each of the 1,770 nets with at least two pads, RSpice solves a separate 100 mA DC test on a copper resistor at the project minimum of 0.20 mm. The probe columns describe that comparison current only. The 557 single-pad nets have no inter-pad conductor. These include the intentional open RMS taps on ACV-MANUAL.
- [branches.csv](branches.csv) lists 460 cases with explicit endpoints. Filter by board, net and fixture. The pin names omit the common board prefix. Each row gives the selected current waveform, width needed for heating and drop separately, the larger rounded width, and the resulting peak millivolts and average copper loss in milliwatts. Each case considers one segment. Different taps, shunts and assembly options are alternatives.
- [bridges.csv](bridges.csv) records the source sweep, steady RMS and peak currents, capacitor ripple and first-cycle peak. See the [DCP layout implications](../DCP/trace-current.md) before choosing a width.
- The [FPGA slot restrictions](../FPGA/README.md) still require card-specific review. Physical supply numbering agrees with [ADA-IO](../ADA-IO/README.md), but positions 10 and 11 differ and only CONN3 pairs the N signals.

At 100 mA, 60 estimated paths exceed 50 mV at 0.20 mm. In `nets.csv`, the probe voltage and copper loss use the existing floor, and `probe100mA_mm` gives the width that would meet the targets at this hypothetical current. A signal carrying only microamps may be perfectly adequate at the floor.

The load status is deliberately separate from the 100 mA test. There are 118 nets with a branch case, 178 with rail or base-drive sensitivity cases only, 53 requiring FPGA card compatibility review, six with Kelvin connections and 1,415 needing load data. Compatibility and Kelvin flags take priority over other classifications. A branch case may cover only one part of a shared net. The `max_case_mm` field includes stress and sensitivity tests. It must not be imported as a blanket routing rule.

For nets marked `needs load`, `floor_DC_limit_A` gives the smaller of the heat and voltage-drop current estimates at the existing minimum width. A blank width means the operating current is unknown. Actual consumption requires a source, load, duty cycle and operating mode. Internal FPGA activity, attached modules, external loads, inrush and simultaneous return currents cannot be inferred from connectivity. For switching signals, also check edge rate, impedance, crosstalk and the return path.

## DC width examples

Widths in mm, rounded **up** to 0.05 mm. The column heading is the length of one copper conductor.

| Current | 10 mm | 25 mm | 50 mm | 100 mm | 150 mm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.10 A | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 |
| 0.25 A | 0.20 | 0.20 | 0.20 | 0.30 | 0.45 |
| 0.50 A | 0.20 | 0.20 | 0.30 | 0.60 | 0.85 |
| 1.00 A | 0.35 | 0.35 | 0.60 | 1.15 | 1.70 |
| 2.00 A | 0.80 | 0.80 | 1.15 | 2.25 | 3.35 |
| 2.50 A | 1.10 | 1.10 | 1.40 | 2.80 | 4.15 |
| 4.00 A | 2.05 | 2.05 | 2.25 | 4.45 | 6.65 |

## Calculation

The board reader transforms local pad coordinates using the saved footprint rotation. The length estimate is 1.25 times the Manhattan distance between the specified pads. This 25% routing allowance is an assumption. For the inventory it uses the most distant pair on the net, which can differ substantially from a branched or plane return. Repeat the calculation with actual lengths and branch currents after routing.

Use RMS current for heating and peak magnitude for instantaneous drop. The external-layer [IPC-2221 curve fit](https://bspicesim.com/calculators/trace) gives an initial thermal cross-section. It does not predict the assembled board's temperature. Use [IPC-2152](https://www.ipc.org/TOC/IPC-2152.pdf) and the actual stack-up, copper planes, nearby dissipating parts, enclosure and airflow for the thermal review. The calculation uses an annealed copper approximation with a [temperature coefficient of 0.00393 per °C](https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular24e6.pdf#page=27).

```text
A_mil² = (I_rms / (0.048 × ΔT^0.44))^(1 / 0.725)
w_heat_mm = A_mil² × 0.0254² / t_mm
ρ_Ωmm = 1.724e−5 × (1 + 0.00393 × (T_copper − 20))
w_drop_mm = ρ × length_mm × I_peak / (t_mm × 0.050)
w_screen_mm = round_up_0.05(max(project_floor, w_heat_mm, w_drop_mm))
R_Ω = ρ × length_mm / (t_mm × w_screen_mm)
P_copper_W = I_rms² × R_Ω
V_peak = I_peak × R_Ω
```

The voltage drop at a given instant is independent of the watts delivered to the load at a different voltage. A mains net also needs insulation, spacing, fault and protection review. The width calculation says nothing about those limits. Check holes, vias, thermal relief spokes, neck-downs, terminal contacts and wire sizes separately.

## Model boundaries

- [loads.sp](loads.sp) uses isolated test circuits. [DCG](../DCG/README.md) uses 0.94 V across the selected shunt for 2 A through 2 mA. The 2 A output path uses the same magnitude in its return. A base-current sensitivity case assumes 100 mA. [EDL](../EDL/README.md) uses 0.20 V across the selected shunt, with the full 2 A checked on either parallel device branch. These cases exclude regulation transients, fault energy and transistor dissipation.
- [DIV](../DIV/README.md) uses 2.5 A for the measurement range. The 10 A marking at PL8 is a separate stress case. At 10 A, R38 alone would dissipate 10 W. No duration or rating is inferred. Split force and sense at the shunt terminals and allocate a measurement error budget. Even 1 mΩ in a sensed 0.1 Ω path gives a 1% error.
- OUT8 uses the 1 A artwork marking and an assumed 1.5 V Darlington drop. SSR8 uses a single resistive 500 W load at 230 V RMS from the [article](../../ctLab/schalter-satt-291054.md). The model excludes inductive loads, switching transients, isolation and cooling. The [manual ACV supply allowance](../../ctLab/vermessener-klang-291360.md) is 5 V at 200 mA.
- [sample.sp](sample.sp) applies the [DA12-8 step](../DA12-8/r11.md) once per millisecond with 220 Ω, 180 Ω assumed switch resistance and 100 nF. The ideal peak is about 51.2 mA. Each channel is checked at the full update rate as a bound. The 5 V pull-up cases check only the named local resistor with its bus held low.
- The rail sensitivity fixtures use 50 mA for small modules, 100 mA for analogue rails, 250 mA for digital rails and 500 mA for backplane or FPGA tests. These are imposed test currents. Confirm the slot population and load sum before assigning any trunk width. The 50 mV allowance can exceed the remaining supply margin on [FPGA](../FPGA/README.md).
- [bridge.sp](bridge.sp) represents a full-wave secondary with 1.6 V total fixed diode loss, 20 mΩ extra conducting resistance and a current sink that ramps up below its compliance voltage. The source resistances are hypothetical. Balanced ±15 V sources use a 30 V winding and two 470 µF capacitors in series, with 100 mA load and 2 Ω source. Other auxiliary cases use 250 mA and 1 Ω. These cases omit unequal center-tap currents, saturation, leakage inductance and regulator dropout.
- Shared net names do not establish which segment carries which current. Sum simultaneous currents with their signs at each junction, then calculate RMS. Keep DCG PL7 pins 2 and 3 and EDL PL11 pins 2 and 3 clear of load-current drops. EDL PL11.3 shares AGnd, so its Kelvin flag applies to the sense branch.

## Reproduce

Run from the repository root with Python 3.10+ and RSpice. The checked-in run used RSpice 0.1.0 at commit `b5e76846c0`. Use `--out` for a separate results directory.

```powershell
py KiCad/trace-widths/budget.py --rspice D:/GitHub/RSpice/target/debug/rspice.exe
py KiCad/trace-widths/routed.py
py -m unittest discover -s KiCad/trace-widths
```

The script verifies connected endpoints, selected shunt, pull-up and capacitor values, the DC probe against Ohm's law, known load currents and full-cycle charge balance. It integrates piecewise-linear current over the exported time steps. Regenerate after footprint, circuit or load changes. Check the fixture values against the selected BOM when a component changes.
