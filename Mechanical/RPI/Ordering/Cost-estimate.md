# RPI8 delivered cost for five carriers

Estimated for Austria using the 25 December 2026 BOM and board pricing. Five complete sets for self-assembly, no new Raspberry Pis, racks, ESP32 panels or display cables. Includes the on-board PL1 and fuse so a display can be added later. Reuse existing rack wiring, guides and Opto-Bus cables. Select one column for the entire order.

| Five units, EUR | [Mean Well](RPI8-5-M.csv) | [RECOM](RPI8-5-R.csv) |
| --- | ---: | ---: |
| Five bare PCBs, one lot | 41.52 | 41.52 |
| Components, sockets and five power supplies | 131.70 | 163.60 |
| Five 8 HP plates, laser cut | 87.15 | 87.15 |
| Clear anodizing | 50.00 | 50.00 |
| Five printed port inserts | 60.00 | 60.00 |
| Ten brackets, screws, nuts, washers and sleeves | 42.50 | 42.50 |
| **Parts before tax** | **412.87** | **444.77** |
| Freight allowance | 57.57 | 76.57 |
| Austrian VAT, 20% including freight | 94.09 | 104.27 |
| **Delivered estimate** | **564.53** | **625.61** |
| **Per host** | **112.91** | **125.12** |

**PCBs and finished metal plates alone** cost €178.67 net. Allowing €7.62 for PCB freight, €10 for plate delivery and 20% VAT gives €235.55 delivered for five pairs. Skipping anodizing would save €60 including VAT if quoted separately. The printed inserts are separate from the plates.

## Freight assumptions

- [PCBWay](https://www.pcbway.com/QuickOrderOnline.aspx) showed USD 8.15 for the five-board shipment, approximately €7.62.
- [DigiKey Austria](https://www.digikey.at/de/help-support/delivery-information) lists free shipping from €75 and €25 below. The electronics basket is €104.45 with Mean Well or €47.80 without the supplies.
- [RS Austria](https://at.rs-online.com/web/content/hilfe/hilfe-inhalte/lieferung) lists €14.95 below €50 and €8.95 below €100. Assume a single RS shipment for brackets (€10.20) and any RECOM supplies (€88.55). Confirm Austrian availability at the German bracket allowance.
- Allow €10 each for plate and insert delivery plus €15 for consolidated hardware, socket and connector sourcing. Supplier links identify parts. The estimate assumes small parts can be grouped into these shipments.
- Apply the [Austrian standard VAT rate](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html) once to net prices and freight. Excludes tools, labour, certification, additional import handling and excess pack quantities. No volume discounts assumed. The metalwork, inserts and consolidated freight are budget allowances. A €600 budget for Mean Well leaves roughly €35 headroom.

## Optional Pi 5 and C6 build

Including a purchased Pi 5, control module and cable, one allocated PCB pair costs €282.73 for the Mean Well build or €289.11 for RECOM, all components included. Buying both five-board lots for one assembly raises those totals to €319.69 and €326.07 respectively, before VAT and shipping. These figures are separate from the five-host order above.

## Bare board comparison

The [PCBWay calculator](https://www.pcbway.com/QuickOrderOnline.aspx) showed the following standard fabrication prices on 25 December. The smallest listed quantity was five. The inputs were single boards, one design per order line, two layers, FR-4 TG 150–160, 1.6 mm, 1 oz, 6/6 mil, 0.30 mm minimum drill setting, green mask, white legend, tented vias and lead-free HASL. No design files were uploaded. Final supplier review is outstanding, especially for the [display encoder slots](README.md#bare-board-quotes).

| Bare board | Size in mm | Five in USD | Five in EUR | One in EUR |
| --- | --- | ---: | ---: | ---: |
| RPI8 | 160 × 100 | 44.41 | 41.52 | 8.30 |
| EFP-C6 | 43.18 × 100 | 5.00 | 4.68 | 0.94 |
| Both | | 49.41 | 46.20 | 9.24 |

USD amounts were divided by 1.0695 USD per EUR using the [ECB reference rate](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) for 24 December 2026. Lot and unit amounts are rounded independently. Global Standard Shipping to Austria showed USD 8.15 and USD 5.76 for separate shipments, about €13.01 combined. A consolidated shipment may differ. No freight is included in the table.

## Metalwork

Allow €17.43 to cut each 40.34 × 128.40 × 2.5 mm AlMg3 plate plus €10 for finishing. The [panel inquiry](Anfrage-RPI8-5.txt) requests a batch quote. The 10 closed contours include four Ø2.8 holes. Check [vendor constraints](README.md#laser-cut-plates) and [bracket dimensions](../Stock-fit/README.md) before releasing the order.
