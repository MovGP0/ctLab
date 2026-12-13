# ctLab projects

Open [ctLab.kicad_pro](ctLab.kicad_pro) for the example harness. Each group shows the two ends of a cable or a mating pair. The connector symbols are excluded from the overview BOM and board. External power for EDL, ACV and FPGA is outside this example. The example uses one PM8 on ADA-IO and one TRMSC on DIV.

Open the project inside the corresponding board directory for its schematic, BOM and PCB. For example, [DIV/DIV.kicad_pro](DIV/DIV.kicad_pro) opens the voltmeter. The PCB files are empty layout starting points. Several schematics are still in progress.

## Shared modules

The [14-pin supply input](shared/PowerInput.kicad_sch) and [Opto-Bus receiver, transmitter and return jumpers](shared/OptoBus.kicad_sch) are shared by ACV, ADA-IO, DDS and both DIV projects. The parent sheets connect the local rails and UART signals. The power input keeps AGnd and DGnd separate. Each board contains its own ground link and filtering.

Open shared sheets through a board project so KiCad selects the correct instance references. For example, the transmitter resistor is `ADAIO.R1` on ADA-IO and `DIV.R2` on DIV. Check each affected project after changing common circuitry.

## DIV reference selection

| Project | Reference | Test point |
| --- | --- | --- |
| [DIV](DIV/DIV.kicad_pro) | U3, LT1019-2.5 | U3 pin 6 |
| [DIV-LM399](DIV-LM399/DIV-LM399.kicad_pro) | U8, LM399 with U5, OP27 | U5 pin 6 |

Both projects use the same `DIV.` designators and connectors. Edit [range selection](shared/DIV/Range.kicad_sch), [acquisition](shared/DIV/Acquisition.kicad_sch) and [controller](shared/DIV/Controller.kicad_sch) through either project's hierarchy. Changes to these files affect both variants. Close the other project before editing a shared sheet to avoid saving an older copy over the changes.

The [DIV article](../ctLab/0802%20messwerkeln-291398.md) describes the two reference circuits and adjustment of R17. R13 is optional for LF411 offset adjustment. The article lists R23 as 0806. The schematic assumes 0805 pending a package check. R38 uses the 27.5 mm current terminals of the [A-H2](https://www.isabellenhuette.com/hubfs/143808517/files/Data%20sheets/A-H.pdf) option. The two inner sense pads are unused. Check package fit and thermal limits before layout.

## IFP and PS3-2

[IFP](IFP/IFP.kicad_pro) shows USB, RS-232 and XPort together, with JP1–JP3 controlling which transmitters can drive the bus. R1 is reserved for testing. The XPort shield follows the article's connection to the interface return. Review the chassis grounding and thermal recommendations in the [Lantronix guide, p. 12](https://cdn.lantronix.com/wp-content/uploads/pdf/900-310M_XPort_IG_10042022.pdf#page=12) before layout. The DE9 mechanical mounting pads are unconnected.

[PS3-2](PS3-2/PS3-2.kicad_pro) uses the BLOCK FL 6 transformers by default. The `EI38` variant selects the HAHN BV EI 382 alternatives. Each primary and secondary winding pair uses the manufacturer's pad numbers, which differ from the article's generic symbols. Never populate both alternatives in the same position. JP1 and JP2 are for testing only.

The 6 V secondary option uses LM2940CT-5.0 regulators. C19 and C20 (47 µF nominal) supplement the 100 nF outputs in the drawing. See the [capacitor calculations and RSpice results](PS3-2/lm2940.md). **Check the [12 V relay pickup margin](PS3-2/relay-supply.md) before pairing this supply with DDS or DIV.** The raw rail is separate from the regulated 5 V output.

These are schematic captures only. Mains protection, insulation, clearances, transformer polarity, panel fit and heat dissipation require independent review before construction. The IFP drawing assumes upstream protection.

## DCG

[DCG](DCG/DCG.kicad_pro) and [DCG-12](DCG-12/DCG-12.kicad_pro) use the same controller, setpoint, voltage, current and output sheets plus the shared power and Opto-Bus sheets. See [DCG assembly and compensation notes](DCG/README.md).

## EDL

[EDL](EDL/EDL.kicad_pro) uses the common supply and Opto-Bus sheets. Select the `SO8` variant for the surface-mount DAC. See the [R69 simulation and assembly checks](EDL/README.md).

## ACV and ADC192

[ACV](ACV/ACV.kicad_pro) has digital control. PL6 and PL9 mate with ADC192 PL1 and PL2. [ACV-MANUAL](ACV-MANUAL/ACV-MANUAL.kicad_pro) has the rotary switch and standalone converter. Both projects use [Range](shared/ACV/Range.kicad_sch) and [Stereo](shared/ACV/Stereo.kicad_sch) and retain the `ACV.` references. See the [power calculations, switch wiring and RMS channel assignments](ACV/README.md).

## DDS and TRMSC

[DDS](DDS/DDS.kicad_pro) defaults to the low impedance output. Choose the `50R` KiCad variant for the six alternate output resistors. R10 and U13 are omitted per the parts list in c’t 15/2007, p. 192. R36 and R58 use the RXEF010 option. The test points on both boards assume Keystone 5000 terminals.

[TRMSC](TRMSC/TRMSC.kicad_pro) defaults to the DDS assembly, which plugs into DDS.PL5. Fit JP2 if the external 22 kΩ vernier is absent. For either DIV board, select the `DIV` variant before exporting the BOM. It changes R3, R7, R8, R10, R11 and R20, specifies the JP2 shunt and omits PL3–PL5 per the [DIV article](../ctLab/0802%20messwerkeln-291398.md). Connect PL1 to DIV.M1 and PL2 pin 2 to DIV.PL7 pin 1 with the return on PL2 pin 1.

The TRMSC parts list specifies C21 as 22 pF and also lists it as omitted. The circuit drawing shows 22 pF for C21 and leaves C20 and C22 unspecified. The schematic uses 22 pF for C21 and marks C20 and C22 DNP. Check these positions against the physical board before assembly.

## Panel and ADA-IO cards

- PM8 uses a vertical ALPS EC11E push encoder as an alternative to the Panasonic example in the article. Check the shaft, mounting holes and panel fit before layout.
- The ADA-IO cards number their DIN 41612 type B contacts at the mating face. The card drawings show positions 32 through 1 opposite backplane positions 1 through 32. Both rows are populated. For example, ADC0 on the IO8-32 drawing at position 20 mates with a13 and b13.
- IO8-32 PL6 uses the six contacts in the circuit drawing. The parts list describes all six headers as ten-pin.
- DA12-8 uses the LTC1257 population. [R11](DA12-8/r11.md) follows the 220 Ω callout on the schematic. The parts list specifies 100 Ω.

## Libraries and naming

The project library tables use paths relative to `${KIPRJMOD}`. Keep the [symbols](libraries/ctLab.kicad_sym) and [footprints](libraries/ctLab.pretty) together in this checkout. Standard library parts use KiCad 10 libraries.

Use the board prefix on designators and signal labels, for example `DIV.U1:XTAL2` or `DIV.U1:Pin12`. Reuse the same label at every endpoint of the signal. Supply labels keep the rail names from the articles. The DIN 40719-2 and EN IEC 81346-2:2019 fields store component class codes. Where the article specifies only a generic part, a datasheet can describe a representative family.

## Checks

Run `py KiCad/check_projects.py` from the repository root with KiCad 10 on the search path, or pass `--cli` followed by the path to the executable. The checker exports each project, validates its library paths, checks the cable pairs and compares the two DIV netlists. Add `--strict` to fail on ERC errors or missing component links. A link check verifies that a URL is present and does not check the remote server.
