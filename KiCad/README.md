# ctLab projects

Open [ctLab.kicad_pro](ctLab.kicad_pro) for the example harness. Each group shows the two ends of a cable or a mating pair. The connector symbols are excluded from the overview BOM and board. External power for EDL, ACV and FPGA is outside this example. The example uses one PM8 on ADA-IO and one TRMSC on DIV.

Open the project inside the corresponding board directory for its schematic, BOM and PCB. For example, [DIV/DIV.kicad_pro](DIV/DIV.kicad_pro) opens the voltmeter. The connector overview has no physical board. Check the project notes and mechanical drawings before ordering parts.

All 30 layout files have routed copper. DIV and DIV-LM399 are two assemblies of the same layout. The new [Pi 3B / 3B+ / 4B / 5 carrier](RPI/README.md) and two ESP32 panels ([Feather](EFP/README.md) and [Waveshare](EFP-C6/README.md)) are original designs. For the historical boards, article drawings and Heise copper plots guide the placement, layer choices and trace paths. Where footprints or pin positions differ, the routing uses new paths and vias. None has fabrication approval. See the [advisory width warnings](trace-widths/README.md) and [FPGA expansion connector warning](FPGA/README.md).

| Function | Projects |
| --- | --- |
| Pi host and optional panel | [RPI](RPI/RPI.kicad_pro) or [alternative power modules](RPIF/README.md), [EFP](EFP/EFP.kicad_pro) or [EFP-C6](EFP-C6/EFP-C6.kicad_pro). Use PS3-2 for card supplies. The example harness retains IFP. |
| Host and power | [IFP](IFP/IFP.kicad_pro), [PS3-2](PS3-2/PS3-2.kicad_pro) |
| Panel and backplane | [PM8](PM8/PM8.kicad_pro), [ADA-IO](ADA-IO/ADA-IO.kicad_pro) |
| Expansion cards | [IO8-32](IO8-32/IO8-32.kicad_pro), [AD16-8](AD16-8/AD16-8.kicad_pro), [DA12-8](DA12-8/DA12-8.kicad_pro), [OUT8](OUT8/OUT8.kicad_pro), [SSR8](SSR8/SSR8.kicad_pro) |
| Measurement and generation | [DIV](DIV/DIV.kicad_pro), [DIV-LM399](DIV-LM399/DIV-LM399.kicad_pro), [DDS](DDS/DDS.kicad_pro), [TRMSC](TRMSC/TRMSC.kicad_pro) |
| Supply and load | [DCG](DCG/DCG.kicad_pro), [DCG-12](DCG-12/DCG-12.kicad_pro), [DCG-FIX](DCG-FIX/DCG-FIX.kicad_pro), [DCP](DCP/DCP.kicad_pro), [EDL](EDL/EDL.kicad_pro) |
| Audio | [ACV](ACV/ACV.kicad_pro), [ACV-MANUAL](ACV-MANUAL/ACV-MANUAL.kicad_pro), [ADC192](ADC192/ADC192.kicad_pro) |
| Programmable logic | [FPGA](FPGA/FPGA.kicad_pro), [JTAG](JTAG/JTAG.kicad_pro) |

## Placement and assembly

The [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) supplies the assembly drawings and copper plots. Most footprint placements use a 5 mil (0.127 mm) grid relative to the upper left of each outline. Metric pad positions follow the footprint drawings. Larger replacement parts, terminal pitch and courtyards required changes from the original illustrations. These files contain 1,741 board footprints. The additional ACV-MANUAL selector is wired off-board.

| Outline in mm | Boards |
| --- | --- |
| 160 × 100 | ACV, ACV-MANUAL, ADA-IO, DCG, DCG-12, DCP, DDS, DIV, DIV-LM399, EDL, FPGA, IFP, PS3-2, RPI, RPIF, RPIR, RPIM, RPIC (notched) |
| 100 × 64.9 | AD16-8, DA12-8, IO8-32 |
| 100 × 79.7 | OUT8, SSR8 |
| 73 × 100 | [ADC192](ADC192/README.md) and [TRMSC](TRMSC/README.md) both have an upper left corner cutout |
| 43.18 × 100 | EFP, EFP-C6, PM8 |
| 30.48 × 33.02 | DCG-FIX |
| 58.3 × 64 | JTAG |

The 3D viewer can leave a footprint empty when the selected assembly marks it DNP. Examples include the [optional DIV.R13 offset adjustment](DIV/README.md) and [DCG.Q12 when using DCP](DCG/README.md). [DCG-FIX](DCG-FIX/README.md) has two underside headers and needs a wire to host U6 pin 2. See [PM8](PM8/README.md) for the separate Enter button position and [ADA-IO](ADA-IO/README.md) for the DIN connector profiles.

Keep the local rules with [DDS](DDS/README.md) and [PS3-2](PS3-2/README.md). They cover the pad spacing within DDS.U7 and three mutually exclusive transformer pairs, respectively. Placement checks do not establish panel or heatsink fit, electrical isolation, thermal performance or suitability for fabrication. All Pi carriers, IFP, PS3-2, SSR8 and DCP need separate mains and protection review.

## Shared modules

The [14-pin supply input](shared/PowerInput.kicad_sch) and [Opto-Bus receiver, transmitter and return jumpers](shared/OptoBus.kicad_sch) are shared by ACV, ADA-IO, DDS, EDL, both DCG hosts and both DIV projects. FPGA shares the supply input and uses an [0805 Opto-Bus](FPGA/OptoBus0805.kicad_sch). The parent sheets connect the local rails and UART signals. The power sheet exposes AGnd and DGnd separately. FPGA joins them at PL1 per the article.

Open shared sheets through a board project so KiCad selects the correct instance references. For example, the transmitter resistor is `ADAIO.R1` on ADA-IO and `DIV.R2` on DIV. Check each affected project after changing common circuitry.

## DIV reference selection

| Project | Reference | Test point |
| --- | --- | --- |
| [DIV](DIV/DIV.kicad_pro) | U3, LT1019-2.5 | U3 pin 6 |
| [DIV-LM399](DIV-LM399/DIV-LM399.kicad_pro) | U8, LM399 with U5, OP27 | U5 pin 6 |

These are two assemblies of **one PCB**. Both projects include all pads and use the same `DIV.` designators and connectors. Edit [range selection](shared/DIV/Range.kicad_sch), [acquisition](shared/DIV/Acquisition.kicad_sch) and [controller](shared/DIV/Controller.kicad_sch) through either project's hierarchy. Changes to these files affect both variants. Close the other project before editing a shared sheet to avoid saving an older copy over the changes.

The [DIV article](../ctLab/0802%20messwerkeln-291398.md) describes the two reference circuits and adjustment of R17. R13 is optional for LF411 offset adjustment. The article lists R23 as 0806. The schematic assumes 0805 pending a package check. R38 uses the 27.5 mm current terminals of the [A-H2](https://www.isabellenhuette.com/hubfs/143808517/files/Data%20sheets/A-H.pdf) option. The two inner sense pads are unused. Check package fit and thermal limits before manufacture.

## IFP and PS3-2

[IFP](IFP/IFP.kicad_pro) shows USB, RS-232 and XPort together, with JP1–JP3 controlling which transmitters can drive the bus. R1 is reserved for testing. The XPort shield follows the article's connection to the interface return. Review the chassis grounding and thermal recommendations in the [Lantronix guide, p. 12](https://cdn.lantronix.com/wp-content/uploads/pdf/900-310M_XPort_IG_10042022.pdf#page=12) before manufacture. The DE9 mechanical mounting pads are unconnected.

[PS3-2](PS3-2/PS3-2.kicad_pro) uses the BLOCK FL 6 transformers by default. The `EI38` variant selects the HAHN BV EI 382 alternatives. Each primary and secondary winding pair uses the manufacturer's pad numbers, which differ from the article's generic symbols. Never populate both alternatives in the same position. JP1 and JP2 are for testing only.

The 6 V secondary option uses LM2940CT-5.0 regulators. C19 and C20 (47 µF nominal) supplement the 100 nF outputs in the drawing. See the [capacitor calculations and RSpice results](PS3-2/lm2940.md). **Check the [12 V relay pickup margin](PS3-2/relay-supply.md) before pairing this supply with DDS or DIV.** The raw rail is separate from the regulated 5 V output.

These are schematic captures only. Mains protection, insulation, clearances, transformer polarity, panel fit and heat dissipation require independent review before construction. The IFP drawing assumes upstream protection.

## DCG and DCP

[DCG](DCG/DCG.kicad_pro) and [DCG-12](DCG-12/DCG-12.kicad_pro) use the same controller, setpoint, voltage, current and output sheets plus the shared power and Opto-Bus sheets. See [DCG assembly and compensation notes](DCG/README.md).

The optional [DCG-FIX](DCG-FIX/README.md) replaces the host U10 and U13 and adds one wire to U6.2. Select matching BOM variants before ordering. The [DCP supply notes](DCP/README.md) cover reservoir voltage, regulator headroom and the two transformer taps. Review those limits before using the supply.

## FPGA and JTAG

The [FPGA notes](FPGA/README.md) describe expansion pin assignments, the alternative SD socket and the unresolved core and auxiliary supply margins. The [JTAG adapter](JTAG/README.md) uses the original 14-pin header. Check voltage compatibility in both directions. The original adapter schematic and FPGA connector table are in the [Heise project archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip).

## EDL

[EDL](EDL/EDL.kicad_pro) uses the common supply and Opto-Bus sheets. Select the `SO8` variant for the surface-mount DAC. See the [R69 simulation and assembly checks](EDL/README.md).

## ACV and ADC192

[ACV](ACV/ACV.kicad_pro) has digital control. PL6 and PL9 mate with ADC192 PL1 and PL2. [ACV-MANUAL](ACV-MANUAL/ACV-MANUAL.kicad_pro) has the rotary switch and standalone converter. Both projects use [Range](shared/ACV/Range.kicad_sch) and [Stereo](shared/ACV/Stereo.kicad_sch) and retain the `ACV.` references. See the [power calculations, switch wiring and RMS channel assignments](ACV/README.md).

## DDS and TRMSC

[DDS](DDS/DDS.kicad_pro) defaults to the low impedance output. Choose the `50R` KiCad variant for the six alternate output resistors. R10 and U13 are omitted per the parts list in c’t 15/2007, p. 192. R36 and R58 use the RXEF010 option. The test points on both boards assume Keystone 5000 terminals.

[TRMSC](TRMSC/TRMSC.kicad_pro) defaults to the DDS assembly, which plugs into DDS.PL5. Fit JP2 if the external 22 kΩ vernier is absent. For either DIV board, select the `DIV` variant before exporting the BOM. It changes R3, R7, R8, R10, R11 and R20, specifies the JP2 shunt and omits PL3–PL5 per the [DIV article](../ctLab/0802%20messwerkeln-291398.md). Connect PL1 to DIV.M1 and PL2 pin 2 to DIV.PL7 pin 1 with the return on PL2 pin 1.

The TRMSC parts list specifies C21 as 22 pF and also lists it as omitted. The circuit drawing shows 22 pF for C21 and leaves C20 and C22 unspecified. The schematic uses 22 pF for C21 and marks C20 and C22 DNP. Check these positions against the physical board before assembly.

## Panel and ADA-IO cards

- PM8 uses a vertical ALPS EC11E push encoder as an alternative to the Panasonic example in the article. Check the shaft, mounting holes and panel fit before manufacture.
- [ADA-IO and its cards](ADA-IO/README.md) use the same physical DIN contact numbers on both sides. IO8-32 ADC0 mates with a20 and b20. The printed ADA-IO backplane schematic numbers that position 13. Check the [FPGA slot restrictions](FPGA/README.md) before considering any card on FPGA.
- Check [IO8-32 PL3 pin 10](IO8-32/README.md) before connecting a cable. IO8-32 PL6 uses the six contacts in the circuit drawing. The parts list describes all six headers as ten-pin.
- DA12-8 uses the LTC1257 population. [R11](DA12-8/r11.md) follows the 220 Ω callout on the schematic. The parts list specifies 100 Ω.

## Libraries and naming

The project library tables use paths relative to `${KIPRJMOD}`. Keep the [symbols](libraries/ctLab.kicad_sym) and [footprints](libraries/ctLab.pretty) together in this checkout. Standard library parts use KiCad 10 libraries. The [3D inventory](libraries/README.md) lists the project-specific STEP files and adapted footprints. The [datasheet index](../datasheets/README.md) maps each designator to its PDF.

Use the board prefix on designators and signal labels, for example `DIV.U1:XTAL2` or `DIV.U1:Pin12`. Reuse the same label at every endpoint of the signal. Supply labels keep the rail names from the articles. The DIN 40719-2 and EN IEC 81346-2:2019 fields store component class codes. Where the article specifies only a generic part, a datasheet can describe a representative family.

Further assembly notes cover [DIV](DIV/README.md), [DDS](DDS/README.md), [TRMSC](TRMSC/README.md), [IFP](IFP/README.md), [PM8](PM8/README.md) and [IO8-32](IO8-32/README.md).

## Checks

Run `py KiCad/check_projects.py --strict` from the repository root with KiCad 10 on the search path, or pass `--cli` followed by the path to the executable. The checker exports each project, checks ERC, class fields, cable pairs, selected circuits and variant BOMs, and compares common nets in the DIV, ACV and DCG pairs. It checks that each required URL is present. Remote availability needs a separate check. It compares pins with custom footprint pads and checks stock footprints when the standard library is installed beside KiCad or located by `KICAD10_FOOTPRINT_DIR`. The only allowed extra pads are the two unused DIV shunt sense contacts, the IFP DE9 shell and the PM8 encoder mounts.

Add `--layouts` to resolve 3D paths on every board project. The checker compares placed references and model lists, verifies the IO8 rows, PL6 orientation and all 14 DCG shield contacts, and runs DRC with schematic parity. It checks the physical cutouts on ADC192 and TRMSC, refills zones for the check and requires full connectivity on every board. Use the complete KiCad 10 installation or set `KICAD10_FOOTPRINT_DIR` and `KICAD10_3DMODEL_DIR` to the installed libraries.
