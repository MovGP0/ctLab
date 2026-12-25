# Ordering RPI8 carriers

**Five hosts with existing Pis and racks.** Use either [Mean Well](RPI8-5-M.csv) or [RECOM](RPI8-5-R.csv). Each list includes five rectangular PCBs, all carrier components, five aluminium plates, ten zinc brackets, fixings and five inserts. Choose the [insert for each Pi](../U1-options.csv). Leave PL1 unplugged. The [delivered estimate](Cost-estimate.md) excludes display parts and harnesses.

- [PCB quote ZIP](RPI8-quote.zip) for one design, quantity five.
- [Five-plate quote ZIP](RPI8-5-plates-quote.zip) with one unmarked DXF and [German inquiry](Anfrage-RPI8-5.txt).
- [Bracket and spacer measurements](../Stock-fit/README.md) before approving the drill pattern. Hold manufacture and power-up pending [independent safety review](../../../KiCad/RPI8/README.md#power-and-safety-review).

## Optional display builds

For a complete Pi 5 and C6 system the [Mean Well](Pi5-C6-RPI8-M.csv) and [RECOM](Pi5-C6-RPI8-R.csv) lists each include a new Pi, panel, cable and one allocated PCB pair. The [rack](Optional-rack.csv) is separate. The [base BOM](../BOM.csv) uses the Feather instead. Check the [C6 stack](../README.md#waveshare-flat-panel) before ordering posts.

## Laser-cut plates

[German inquiry and DXFs](Panels-RPI8-quote.zip) · [Read the inquiry](Anfrage.txt) · [Dimension table](../README.md#dimensions-and-installation)

Request **one of each** in 2.5 mm EN AW-5754, deburred on both faces, clear anodizing priced separately. For [RPI8](Panels-RPI8-quote.zip) the host plate measures 40.34 × 128.40 mm and the EFP plate stays at 10 HP. Use only the two CUT drawings for through cuts. The separate MARK_ONLY drawing is optional dark PUSH / SET lettering on the control plate. Leave RPI8 blank. Use a manual inquiry for marking so the shop preserves the shared origin.

Both plates leave 3.00 − 3.30/2 = **1.35 mm** between each rail slot and the outside edge. On EFP, 10.40 − 7.47 − 3.40/2 = **1.23 mm** between the window and the upper left screw hole. The right side mirrors it. Ask for the finished tolerances and flatness. The ±0.10 mm in the inquiry is a target for discussion given the 0.30 mm panel gap and 0.25 mm insert clearance per side.

| Shop | Why request a quote |
| --- | --- |
| [AMT, Germany](https://amt-gmbh-metal.de/laserschneiden/) | First choice for the geometry. Its 0.4 × thickness rule gives 1.00 mm. Ask info@amt-gmbh-metal.de to confirm the alloy, thickness, appearance and finishing. |
| [BeHe, Germany](https://www.behe-lasertechnik.de/aluminium-laserschneiden/) | Lists this alloy in 2.5 mm, one-offs and anodizing via partners. Its [0.5 × thickness guide](https://www.behe-lasertechnik.de/konstruktionsrichtlinien/) gives 1.25 mm. Request an exception for the two 1.23 mm webs via info@behe-lasertechnik.de. |
| [LASIFY, Austria](https://www.lasify.at/laserteile-online-kalkulieren.php) | Local comparison for DXF cutting. Confirm stock, deburring, narrow webs and finishing under its [process guidelines](https://www.lasify.at/randbedingungen.php). |

[LaserBoost](https://www.laserboost.com/tolerances/) specifies 1.75 mm at this thickness. Both plates fall below that shop's published limit. Keep the drawings unchanged pending review.

## Bare board quotes

Request a comparison from [PCBWay](https://www.pcbway.com/QuickOrderOnline.aspx) for both designs in one shipment and [JLCPCB](https://cart.jlcpcb.com/quote) for the carrier. Use one ZIP per design. Ask for the smallest lot and a five-piece price. Compare [Eurocircuits STANDARD pool](https://www.eurocircuits.com/services/standard-pool/) for a European option.

| Quote file | Size in mm | Check in the manufacturer's preview |
| --- | --- | --- |
| [RPI8](RPI8-quote.zip) | 160 × 100 | Rectangular perimeter, two Ø2.8 bracket holes, four Ø2.7 Pi holes, two Ø2.5 rear holes and both PS1 patterns |
| [EFP-C6](EFP-C6-quote.zip) | 43.18 × 100 | Four Ø3.0 profile cuts, four additional Ø2.3 non-plated holes and two plated encoder slots |
| [EFP](EFP-quote.zip) | 43.18 × 100 | Feather alternative only. Four Ø3.0 profile cuts and two plated encoder slots |

Specify single boards, two-layer FR-4, 1.6 mm, nominal 1 oz outer layers. Confirm the **35 µm finished copper** assumption used for the trace calculations. Suggested options are green solder mask, white silkscreen, lead-free HASL, routed edges and electrical test. Omit assembly, stencil and V-scoring.

**Both control boards need slot approval.** The slot ratio is 2.80 / 1.50 = 1.87. [PCBWay lists ratios below 2 in its capability table, item 11](https://www.pcbway.com/capabilities.html). [JLCPCB requests at least 2](https://jlcpcb.com/capabilities/pcb-capabilities). Ask for written confirmation before production.

> Please retain both plated SW1 mounting slots at 2.80 × 1.50 mm overall. The plated drill file specifies a Ø1.50 mm tool with 1.30 mm centre travel. Confirm the finished slot size and plating. Please contact us before moving the slots, substituting round holes or removing plating.

Run `py Mechanical/RPI/Ordering/prepare.py` from the repository root with KiCad 10 after changes. It reads the BOMs, validates the DXF contours and exports seven Gerbers and separate plated and non-plated drill files for each board. EFP has an empty non-plated drill file because its openings are on the profile. Recheck ERC, DRC, schematic parity, panel dimensions and all supplier assumptions before using new exports.
