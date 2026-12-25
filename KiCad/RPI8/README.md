# RPI8 · Rectangular 3U Raspberry Pi carrier

[Project](RPI8.kicad_pro) · [Schematic](RPI8.kicad_sch) · [Routed board](RPI8.kicad_pcb) · [3U assembly](../../Mechanical/RPI/RPI8/Rack-R-C6.sc)

**Prototype for review. Hold fabrication and mains operation until independently assessed.** Fit exactly one supply. Both sets of PS1 holes are wired, including the unused mains pads. Follow the [supply selection and protection notes](../RPIF/README.md) and [host safety review](../RPI/README.md#power-and-safety-review). The printed insert provides trim only. No quote has been requested.

![RECOM assembly in KiCad](RPI8.png)

**Preferred mounting trial.** Check [stock zinc brackets and insulating sleeves](../../Mechanical/RPI/Stock-fit/README.md) before commissioning custom blocks. The PCB, plate and quote files still use the original M2/M3 pattern. Do not mix the two sets of hardware.

## Geometry and cost

The Pi rotates 180° about the insertion axis onto the supply side. Its connectors still face forward. The Pi and PS1 now occupy different lengths of the same side of the carrier. PL4 sits below the Pi, PL1 and PL2 above. The original [GPIO mapping](../RPI/PL4.csv), reserved pins and [Pi settings](../RPI/README.md) still apply. Leave PL1 disconnected on Pi 3B and 3B+.

| Feature | RPIF | RPI8 |
| --- | ---: | ---: |
| Host pitch | 10 HP · 50.80 mm | 8 HP · 40.64 mm |
| Host with optional 10 HP display | 20 HP | 18 HP |
| Laser-cut host plate width | 50.50 mm | 40.34 mm |
| Board depth × height | 160 × 100 mm | 160 × 100 mm |
| Front edge | Stepped opening | Straight |
| Pi board spacing | 11 mm | 19 mm nominal |

The [bare PCB quote package](../../Mechanical/RPI/Ordering/RPI8-quote.zip) has four straight outline segments, no internal milling or slots, four Ø2.50 mm rack holes and four Ø2.70 mm Pi holes in the non-plated drill file. Normal perimeter separation and drilling remain. The rectangular bounding area is unchanged. Request matched quotes before assigning any reduction in bare board cost.

| Choose one PS1 | RECOM RACM30-05SK/277 | Mean Well IRM-30-5 |
| --- | --- | --- |
| Pad prefix | R | M |
| Pi 5 KiCad BOM | [Default](BOM.csv) | [Pi5_IRM](BOM-IRM.csv) |
| Pi 5 and EFP-C6, one PCB pair allocated | [€330.73](../../Mechanical/RPI/Ordering/Pi5-C6-RPI8-R.csv) | [€324.35](../../Mechanical/RPI/Ordering/Pi5-C6-RPI8-M.csv) |
| One build buying both five-board lots | €367.69 | €361.31 |
| SolidCraft host | [R module](../../Mechanical/RPI/RPI8/RPI8-R-Module.sc) | [M module](../../Mechanical/RPI/RPI8/RPI8-M-Module.sc) |
| Rack with EFP-C6 | [R assembly](../../Mechanical/RPI/RPI8/Rack-R-C6.sc) | [M assembly](../../Mechanical/RPI/RPI8/Rack-M-C6.sc) |

Estimates are net before VAT and shipping. The [cost comparison](../../Mechanical/RPI/Ordering/Cost-estimate.md) uses €8.30 per carrier and €0.94 per display PCB from five-piece orders. The narrower plate saves an estimated €0.07. No outline discount is assumed. Confirm hardware, plate, insert and socket prices. For Pi3B, Pi3Bplus and Pi4B select the matching BOM variant, with the _IRM suffix for Mean Well. PS1 defaults to the R model in KiCad. To see the M package, hide the R model and show M in footprint properties. The eight BOM combinations share one PCB. The KiCad Pi model always represents Pi 5.

## Mechanical checks

![Pi 3, 4 and 5 from left to right](../../Mechanical/RPI/RPI8/Front.png)

Use the [8 HP plate DXF](../../Mechanical/RPI/RPI8/RPI8-Panel.dxf) and the compact [Pi 3](../../Mechanical/RPI/RPI8/Insert-Pi3.stl), [Pi 4](../../Mechanical/RPI/RPI8/Insert-Pi4.stl) or [Pi 5](../../Mechanical/RPI/RPI8/Insert-Pi5.stl) insert. The 8 HP insert ears clear the two angle blocks. The [plate quote package](../../Mechanical/RPI/Ordering/Panels-RPI8-quote.zip) includes the unchanged 10 HP EFP plate and its separate marking drawing. The Pi plate stays blank.

* The [Adafruit 1992 socket](https://www.adafruit.com/product/1992) lists 16.5 mm height and 3 mm solder tails. The model assumes a further 2.5 mm for the Pi header base. That gives 3 mm nominal space above a 16 mm jack. Measure the fully seated height, insertion depth, finished drill fit and connector projection with real samples **before** cutting metal or ordering 19 mm spacers and M2.5 × 25 nylon screws. Changing the stack also moves the port openings.
* The Pi PCB ends at board Y = 137 mm. The PL4 shroud starts at 137.4 mm. Check the mating IDC housing, strain relief and ribbon bend in that 0.4 mm lateral margin. Check PL2, the Pi cooler, microSD access and airflow under sustained load. The IRM housing ends 2 mm before the Pi PCB in the nominal model.
* SolidCraft checked Pi 5 with both supplies and Pi 3/4 envelopes with the larger IRM. The modeled parts behind the plate span 3.225–32.125 mm across the two Pi 5 builds. The 8 HP plate ends at 40.34 mm. The next plate starts at 40.64 mm, leaving a 0.30 mm seam. Confirm the rack guide centre at 29.565 mm relative to the plate edge.
* With EFP-C6, both nominal 3U assemblies passed interference checks between components, including fasteners and the 289.07 mm link above the guide. Unplug the link before removing either module. Individual component internals, external bus and mains wiring, ribbon plugs, cable retention, plug insertion and production tolerances require separate review.

[Side view](../../Mechanical/RPI/RPI8/Stack.png) · [Installed](../../Mechanical/RPI/RPI8/Installed.png) · [SolidCraft generator](../../Mechanical/RPI/compact.py)

## Copper checks

[Advisory path report](../trace-widths/routed.csv) flags four paths because the 1.95 mm J8 entries are narrower than a uniform 3.1–3.5 mm estimate. Both layers carry the 5 V feed, with 4 mm trunks and short 1.95 mm entries. RSpice uses the actual lengths and parallel conductors. All six load cases for each pattern and display passed the 35 µm, 10 °C and 50 mV per conductor screen.

| 3 A Pi and 0.75 A C6 allocation | Pi feed | Pi return | Panel feed on host | C6 VBUS |
| --- | ---: | ---: | ---: | ---: |
| [RECOM](power/R/EFP-C6/supply.csv) | 19.41 mV | 14.51 mV | 26.02 mV | 4.42 V |
| [Mean Well](power/M/EFP-C6/supply.csv) | 17.62 mV | 3.70 mV | 24.23 mV | 4.43 V |

The [R Feather](power/R/EFP/supply.csv) and [M Feather](power/M/EFP/supply.csv) runs include the longer panel traces. See [model assumptions](../RPI/power/README.md). Confirm the actual 5 V socket contact rating and temperature, panel voltage margin and transient loads. The single-pin case is a stress calculation. The primary 0.7 A comparison excludes inrush and faults. These results do not qualify the socket, power supply or mains assembly.

From the repository root, use the same commands as [RPIF](../RPIF/README.md#rspice-and-return-planes) with RPI8 in both carrier path positions. Run `py Mechanical/RPI/compact.py` after building the EFP-C6 STEP assembly, then `py Mechanical/RPI/Ordering/prepare.py` to regenerate the local quote packages.
