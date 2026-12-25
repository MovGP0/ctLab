# RPI8 and RPIF prototype costs

Updated 25 December 2026 for a Pi 5 with 4 GB, EFP-C6, cable, both plates and mounting hardware in an existing rack. All amounts are net estimates in euros before freight, tax, import charges, labour and certification. Only PCB and plate costs were revisited. Existing allowances for components, printed parts and hardware still apply.

| Carrier and supply | One build buying both PCB lots | One build allocating one PCB pair |
| --- | ---: | ---: |
| [RPI8 · Mean Well](Pi5-C6-RPI8-M.csv) | **361.31** | **324.35** |
| [RPI8 · RECOM](Pi5-C6-RPI8-R.csv) | 367.69 | 330.73 |
| [RPIF · Mean Well](Pi5-C6-RPIF-M.csv) | 364.49 | 327.53 |
| [RPIF · RECOM](Pi5-C6-RPIF-R.csv) | 370.87 | 333.91 |

The first column pays for ten bare boards and components for **one** build. Four pairs remain. The CSV totals use the second column. For a first order, replace €9.24 with €46.20 once, adding €36.96. Other part pack sizes may also affect checkout.

**Stock hardware option.** If the [bracket fit trial](../Stock-fit/README.md) succeeds, the estimated saving of €41.62 per host brings the first-build totals to €319.69 for Mean Well or €326.07 for RECOM, assuming single-piece purchases. Keep the table above as the baseline until the plate and PCB have been checked with real hardware.

## What changed

RPI8 saves an estimated €3.18 against RPIF with the same supply. The socket accounts for €3.11 of that difference and the smaller plate for about €0.07. The socket change was already included in the previous RPI8 estimate. Switching the PCB allowance from €29 to €9.24 per pair reduces either design's allocated cost by €19.76. That change comes from pricing five of each design. The material and work needed for one set of plates are still budgeted separately.

## Bare board comparison

The [PCBWay calculator](https://www.pcbway.com/QuickOrderOnline.aspx) showed the following standard fabrication prices on 25 December. The smallest listed quantity was five. The inputs were single boards, one design per order line, two layers, FR-4 TG 150–160, 1.6 mm, 1 oz, 6/6 mil, 0.30 mm minimum drill setting, green mask, white legend, tented vias and lead-free HASL. No design files were uploaded. Final supplier review is outstanding, especially for the [display encoder slots](README.md#bare-board-quotes).

| Bare board | Size in mm | Five in USD | Five in EUR | One in EUR |
| --- | --- | ---: | ---: | ---: |
| RPI8 or RPIF | 160 × 100 | 44.41 | 41.52 | 8.30 |
| EFP-C6 | 43.18 × 100 | 5.00 | 4.68 | 0.94 |
| Both | | 49.41 | 46.20 | 9.24 |

USD amounts were divided by 1.0695 USD per EUR using the [ECB reference rate](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) for 24 December 2026. Lot and unit amounts are rounded independently. Global Standard Shipping to Austria showed USD 8.15 and USD 5.76 for separate shipments, about €13.01 combined. A consolidated shipment may differ. No freight is included in the table.

The RPIF outline has 682 mm of straight edges and 65.35 mm of circular openings. RPI8 has 520 mm of edges and moves the eight openings to drilling. That eliminates 227.35 mm of drawn profile, although a factory may already drill the circles. Both occupy 160 cm² of rectangular stock. The calculator gives the same base price, so the estimate assigns **€0 PCB discount** for the geometry alone. Only matched reviews of the [RPIF](RPIF-quote.zip) and [RPI8](RPI8-quote.zip) files could establish a difference. [PCBWay lists possible extra charges](https://www.pcbway.com/helpcenter/paymentproblems/What_PCBs_will_be_charged_of_extra_cost_.html).

## Laser-cut host plate

| Drawing | Width × height in mm | Blank area in mm² | Cut length in mm | Contours | Cutting allowance |
| --- | --- | ---: | ---: | ---: | ---: |
| [10 HP](../RPI-Panel.dxf) | 50.50 × 128.40 | 6,484.20 | 624.12 | 10 | €17.50 |
| [8 HP](../RPI8/RPI8-Panel.dxf) | 40.34 × 128.40 | 5,179.66 | 603.80 | 10 | €17.43 |

The blank shrinks by 20.1%, but only two outside edges shorten. Total laser travel decreases by 3.3%. The 10 HP display plate stays at €17.50 and the two finishes at €20 combined. Both finished plates together are estimated at **€54.93**, down from €55.

[Cut It Fast's AlMg3 rates](https://cutitfast.pl/de/laserschneiden-preise) provide a comparison for the variable costs. Their published 2 and 3 mm rates bracket the specified 2.5 mm stock. Linear interpolation gives €39.50/m² of blank and €1.995/m of cut including the vendor's 23% VAT. The estimated saving is (0.001304544 m² × 39.50 + 0.02032 m × 1.995) / 1.23 ≈ €0.075 before rounding. The calculation uses full precision and rounds once to €0.07. Both plates retain their original material and thickness.

This is a sensitivity estimate applied to the previous budget. [AMT](https://amt-gmbh-metal.de/laserschneiden/) has not priced these drawings. Setup, piercings, deburring and finish are held constant. Minimum charges or nesting could erase the difference. Keep the [prototype release checks](../../../KiCad/RPI8/README.md) in place before manufacture.
