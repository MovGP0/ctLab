# Ordering a Pi 5 host and flat ESP32 panel

For the [8 HP rectangular host](../../../KiCad/RPI8/README.md), choose the [RECOM](Pi5-C6-RPI8-R.csv) or [Mean Well](Pi5-C6-RPI8-M.csv) shopping list and the matching [PCB](RPI8-quote.zip) and [panel pair](Panels-RPI8-quote.zip) quote files. These prototypes use a tall socket, 19 mm nominal spacers and the inserts in [RPI8](../RPI8/). Confirm the mechanical stack and mains safety before ordering.

The [RPI8 and RPIF cost comparison](Cost-estimate.md) separates buying full PCB lots from consuming one pair. Budget **€361.31 net with Mean Well or €367.69 with RECOM** for a single RPI8 build buying five boards of each kind. Allocating one pair gives €324.35 and €330.73 respectively. Freight, tax and any supplier adjustments are extra.

For RPI8, [try the standard SCHROFF brackets first](../Stock-fit/README.md). The [trial parts list](../Stock-fit/Hardware.csv) also covers Pi sleeves and flush EFP-C6 posts. Hold the block order and plate cutting until the offsets are confirmed. The existing quote files and shopping lists describe the machined version.

## Original 10 HP host

Use the [52-line shopping list](Pi5-C6.csv) for **one** Pi 5 and Waveshare assembly in an existing rack. It combines matching parts by supplier. Quantities are per build. The [four optional rack lines](Optional-rack.csv) cover the reference chassis and attachments. Check the contents of the chassis kit before buying strips or guides separately.

**Prototype quotation files only.** Complete the [independent mains safety review](../../../KiCad/RPI/README.md#power-and-safety-review) before releasing the carrier for manufacture or applying power. Confirm the power module, connector fit, front-panel protection and enclosure with real samples. KiCad checks do not certify the rack.

The host ZIP and CSV assume the original HLK-30M05. Decide on [integrated filter options](../../../KiCad/RPI/Supply-options.md) **before buying the host PCB or input components**. All three alternatives require a new layout. This choice leaves the separate display PCB and laser drawings unchanged.

| Build | Estimated EUR excluding VAT |
| --- | ---: |
| Pi 5 4 GB host including plate, insert and mounts | 259.67 |
| Flat EFP-C6 including plate and knob | 97.20 |
| Removable four-wire link | 3.54 |
| **Both in an existing rack** | **360.41** |
| Both if you already have the Pi 5 | 252.93 |
| Both plus new 3U, 84 HP chassis and fittings | 581.81 |

These are allocations from the [base BOM](../BOM.csv) and [C6 replacement rows](../BOM-EFP-C6.csv). The suggested shops have not quoted. The €55 allowance for both plates includes €35 cutting and €20 finishing. The €29 PCB allowance covers one board of each kind. Compare the delivered price of the full batches, including setup, minimum quantities, VAT, freight and any import fees. Pack sizes, tools, labour, certification and spares are extra.

## Dual-pattern carrier alternative

For [RPIF](../../../KiCad/RPIF/README.md) choose **one** replacement shopping list. The [RECOM build](Pi5-C6-RPIF-R.csv) is estimated at €333.91 net and the [Mean Well build](Pi5-C6-RPIF-M.csv) at €327.53 net. Both allocate one pair of PCBs from five-piece lots and include the Pi 5, C6 and link. The [shared PCB quote archive](RPIF-quote.zip) has both four-pin drill patterns. Check all eight plated holes in the preview. The unused pattern is electrically live. The independent safety review also applies here. The original HLK-30M05 and the C-series variant require different boards.

## Check the fit before ordering custom parts

1. Obtain or reuse a [4 GB Pi 5](https://www.berrybase.de/raspberry-pi-5-4gb-ram), one SSW-120-01-G-D and a [Waveshare ESP32-C6-LCD-1.47-M with headers](https://www.waveshare.com/product/esp32-c6-lcd-1.47.htm) with two SSW-109-01-G-S sockets. Check the rack guides, M2.5 strips, installed socket heights, encoder push travel and access for actual plugs.
2. Confirm **HLK-30M05 GaN V1.6** with [Hi-Link](https://www.hlktech.com/en/Goods-332.html). Check the sample against the [pin drawing and case](../../../KiCad/RPI/README.md#module-revisions), including output pins 3 negative and 6 positive. For C3 keep the D6 suffix. [DigiKey lists UPM1E221MPD6](https://www.digikey.at/en/products/detail/nichicon/UPM1E221MPD6/2599587) as unsuitable for new designs. Check stock or qualify a substitute electrically and mechanically for 220 µF, 25 V, Ø10 mm and 5 mm lead spacing.
3. For the flush display, measure the seated board gap G. Order four insulating sleeves of length G − 2.50 mm and four female M3 posts of length G + 5.10 mm − finished plate thickness. The CSV assumes G = 11 mm, giving 8.50 mm sleeves and 13.60 mm posts. [Check thread engagement and glass clearance](../README.md#waveshare-flat-panel).
4. Have two [aluminium mounting blocks](../Block.step) machined to the [M3 front and M2 side thread instructions](../README.md#installation). Send the callouts with the STEP. Print one each of the [Pi 5 insert](../Insert-Pi5.stl), [C6 insert](../Insert-EFP-C6.stl) and [C6 knob](../Knob-C6.step) in black PA12 at 1:1 in mm. Allow adhesive for the knob.
5. The link needs two XHP-4 housings, eight SXH-001T-P0.6 contacts and 2 m total of 24 AWG stranded wire. Allow a few spare contacts and a compatible crimper. Reuse the 10-way Opto-Bus ribbon or source a matching cable. Check boot media, cooling clearance, rack inlet, protective hardware, blanking plates and wiring separately. The optional PL4 GPIO cable is excluded. Other cards still need their own supply.

For the Feather alternative use [BOM.csv](../BOM.csv) with RPI, EFP and Link (€363.48). It replaces the C6 board, printed control parts, sockets and spacer hardware. The two metal plates stay the same. For Pi 4B use the [host substitutions](../U1-options.csv) and corresponding insert. Pi 3B and 3B+ use only the host and Pi 3 insert, without a display or link.

## Laser-cut plates

[German inquiry and DXFs](Panels-quote.zip) · [Read the inquiry](Anfrage.txt) · [Dimension table](../README.md#dimensions-and-installation)

Request **one of each** in 2.5 mm EN AW-5754, deburred on both faces, clear anodizing priced separately. The 10 HP plates measure 50.50 × 128.40 mm. For [RPI8](Panels-RPI8-quote.zip) the host plate measures 40.34 × 128.40 mm and the EFP plate stays at 10 HP. Use only the two CUT drawings for through cuts. The separate MARK_ONLY drawing is optional dark PUSH / SET lettering on the control plate. Leave RPI blank. Use a manual inquiry for marking so the shop preserves the shared origin.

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
| [RPI](RPI-quote.zip) | 160 × 100 | Stepped open cutout, internal corner radii and eight unplated circular profile cuts, four Ø2.5 and four Ø2.7 |
| [RPIF](RPIF-quote.zip) | 160 × 100 | Stepped opening and both PS1 patterns |
| [RPI8](RPI8-quote.zip) | 160 × 100 | Rectangular perimeter, eight round mounting drills and both PS1 patterns |
| [EFP-C6](EFP-C6-quote.zip) | 43.18 × 100 | Four Ø3.0 profile cuts, four additional Ø2.3 non-plated holes and two plated encoder slots |
| [EFP](EFP-quote.zip) | 43.18 × 100 | Feather alternative only. Four Ø3.0 profile cuts and two plated encoder slots |

Specify single boards, two-layer FR-4, 1.6 mm, nominal 1 oz outer layers. Confirm the **35 µm finished copper** assumption used for the trace calculations. Suggested options are green solder mask, white silkscreen, lead-free HASL, routed edges and electrical test. Omit assembly, stencil and V-scoring.

**Both control boards need slot approval.** The slot ratio is 2.80 / 1.50 = 1.87. [PCBWay lists ratios below 2 in its capability table, item 11](https://www.pcbway.com/capabilities.html). [JLCPCB requests at least 2](https://jlcpcb.com/capabilities/pcb-capabilities). Ask for written confirmation before production.

> Please retain both plated SW1 mounting slots at 2.80 × 1.50 mm overall. The plated drill file specifies a Ø1.50 mm tool with 1.30 mm centre travel. Confirm the finished slot size and plating. Please contact us before moving the slots, substituting round holes or removing plating.

Run `py Mechanical/RPI/Ordering/prepare.py` from the repository root with KiCad 10 after changes. It reads the BOMs, validates the DXF contours and exports seven Gerbers and separate plated and non-plated drill files for each board. RPI and EFP have empty non-plated drill files because their unplated openings are on the profile. Recheck ERC, DRC, schematic parity, panel dimensions and all supplier assumptions before using new exports.
