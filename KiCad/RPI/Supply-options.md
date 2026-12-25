# RPI power module options

For an **8 HP rectangular host** use [RPI8](../RPI8/README.md). It shares the RPIF supply choice and has its own PCB, tall socket, plate and inserts.

**First choice to evaluate for fewer parts is RECOM RACM30-05SK/277.** Its solder-in version includes the input filter and fuse. If GaN is essential, retain the present design pending supplier confirmation of the Hi-Link C series. Neither RECOM nor Mean Well identifies the switching technology as GaN in the linked specifications.

The [current PCB](RPI.kicad_pcb), [parts list](../../Mechanical/RPI/Ordering/Pi5-C6.csv) and [quote archive](../../Mechanical/RPI/Ordering/RPI-quote.zip) are for the original HLK-30M05 only. None of these alternatives fits that footprint. Hold fabrication and mains operation for [independent review](README.md#power-and-safety-review).

## Routed prototypes

The [RPIF shared board](../RPIF/README.md) accepts either RECOM or Mean Well at assembly time. One physical PCB and separate BOM selections cover both options. The unused mains holes remain live. For a single pattern use [RPIR](../RPIR/README.md), [RPIM](../RPIM/README.md) or [RPIC](../RPIC/README.md) for the experimental Hi-Link C series. All use the original rack geometry. The original RPI layout remains unchanged.

## What is already isolated

PS1 provides galvanic isolation between the mains input and the 5 V output. The exported KiCad netlist connects PL3 line through FS1, RT1 and L1 pins 1–2 to PS1 pin 1. Neutral goes through L1 pins 3–4 to PS1 pin 2. Both windings carry mains. L1 suppresses common-mode interference. The [8 mm PCB clearance rule](RPI.kicad_dru) protects the separate primary and secondary nets outside PS1 and remains a design target with any module.

The [Hi-Link V1.6 application circuit](../../datasheets/HLK-30M05.pdf#page=8) calls for the fuse, surge varistor and inrush thermistor, and retains the X capacitor and choke for certification. R1 and R2 discharge the X capacitor. Printed pages 1 and 8 give conflicting input-to-output figures of 3000 and 2500 VAC. Request test conditions and applicable approval evidence for the actual part before relying on either figure. [Hi-Link product page](https://www.hlktech.com/en/Goods-332.html)

## Shortlist for a revised board

| Solder-in module | 5 V output | Body in mm | Sourcing indication | Integration and trade-offs |
| --- | --- | --- | --- | --- |
| [RECOM RACM30-05SK/277](https://recom-power.com/pdf/Powerline_AC-DC/RACM30-K_277.pdf) | 6 A, 30 W | 52.5 × 40 × 25.5 | [RS Austria 274-5363](https://at.rs-online.com/web/p/acdc-wandler/2745363) €17.71 net | Internal π filter, T3.15A fuse, Class II, 4 kVAC for one minute. Maximum 30 A cold start at 230 V and 25 °C. Use the plain encapsulated through-hole version. |
| [Mean Well IRM-30-5](https://www.meanwell.com/Upload/PDF/IRM-30/IRM-30-SPEC.PDF) | 6 A, 30 W | 69.5 × 39 × 24 | [DigiKey Germany](https://www.digikey.de/en/products/detail/mean-well-usa-inc/IRM-30-5/7704672) €11.33 net | Integrated Class B filtering, Class II. Typical 45 A cold start at 230 V. Largest footprint. The ST suffix selects screw terminals. |
| [Hi-Link HLK-30M05C](https://hilinkpower.com/ProductCenter/Series.html?Id=102&Name=HLK-30M05C) | 5 A continuous per detailed table | 57.5 × 33.5 × 23.8 | Request production status and a current drawing from [Hi-Link](https://www.hlktech.com/en/Goods-331.html) | GaN and internal filtering. Conflicting filter guidance and output ratings. Pin positions differ from PS1 despite the matching case. |

Prices are single-unit listing snapshots excluding freight. Recheck availability and pricing. The [RECOM sheet](../../datasheets/RACM30-K_277.pdf#page=10) shows 45.72 mm between pin rows and specifies no pin 3 on the single-output model. The [Mean Well drawing](../../datasheets/IRM-30.pdf#page=4) uses 61.5 mm. The existing footprint uses 51 mm.

**Hi-Link C series uncertainty.** The [archived C-series document](../../datasheets/HLK-30M05C.pdf) has V1.4 on its cover despite the V1.5 download name. Page 4 marks the 5 V part under development. Page 6 gives 5 A rated, 6 A short-term and ±0.3 V. Page 10 says the internal EMI components allow omission of the primary X capacitor and choke, while page 11 shows an elaborate external certification circuit. Page 13 changes the AC pin positions and specifies 50.8 mm across the rows. Ask for the released 5 V specification, test configuration and pinout.

## What the potential savings cover

The [costed BOM](../../Mechanical/RPI/BOM.csv) allocates €18 to PS1, €4.50 to L1, €1.45 to C1 and €0.50 to R1 and R2 together. Replacing that €24.45 group with a module that passes system testing without the four external filter parts would save **€6.74 with RECOM** or **€13.12 with Mean Well**. These estimates keep all other costs unchanged. They exclude redesign, validation and any changes in required protection. Do not depopulate the existing board. Removing L1 opens both AC paths.

The Pi 5 and display allocation is 3.85 A or 19.25 W. At rated 30 W, typical efficiencies of 86% and 83% imply roughly 4.9 W and 6.1 W of module heat respectively, using loss = output power × (1 / efficiency − 1). Those figures are full-load comparisons. Measure at the actual rack load and ambient. Recheck rail voltage at J8, ripple, load steps, inrush and temperature derating. Verify the taller RECOM case against the adjacent bay and the wider body against the guides and mounting hardware.

Treat rack protection, fault clearing and surge coordination separately from the module fuse. Verify the necessary external protection with the selected manufacturer's application conditions and the actual inlet. Keep the low-voltage panel branch protection independent. Recheck the new footprint, insulation, routing, EMC of the complete rack and mechanical assembly before releasing a revised design.
