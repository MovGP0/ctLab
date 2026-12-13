# Component models

The board projects share `ctLab.pretty`, `ctLab.3dshapes` and `ctLab.kicad_sym`. Open a board project so that KiCad can resolve the project-relative STEP references. The other 68 footprint types use the standard KiCad 10 footprint and 3D packages.

The STEP files below are simplified SolidCraft placement models. XY dimensions follow the fabrication outlines and pad coordinates, with the PCB Y axis reversed for STEP. The DIN B socket uses the [HARTING drawing](../ADA-IO/README.md). Treat other heights, connector faces, shaft lengths and lead shapes as estimates. These models are unsuitable for tooling, panel cutouts, contact design or final enclosure clearance approval.

Validation used the SolidCraft CLI. The original 40 builds and the two [DCG-FIX underside plug models](../DCG-FIX/README.md) were checked for closed solids and lead positions. Pad centers have a 0.01 mm target tolerance and nominal heights a 0.05 mm target tolerance. The lead count includes repeated pad numbers and metal tabs. Unnumbered mechanical holes do not count as electrical contacts.

The three EDAC models use the flange width, contact pitch, mating shell dimensions and mounting centers from the [634 receptacle](../../datasheets/EDAC-633-634.pdf#page=3), [626 receptacle](../../datasheets/EDAC-625-626.pdf#page=3) and [621 plug](../../datasheets/EDAC-621-622.pdf#page=2) drawings. The 634 has 1.98 mm between mating rows and 2.54 mm between PCB rows. The VGA face follows the supplied photo. Hex posts and contacts are illustrative, with simplified concentric grooves in place of helical threads.

## Footprint sources

The [Molex 5566-08A](../../datasheets/Molex-0039281083.pdf) model shared by DCG, DCG-12 and DCP uses the [SD-5566-002 drawing](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/556/5566/039293046_sd.pdf) and the keyed openings on the KiCad fabrication layer. The PCB tails are on rows 5.50 mm apart. The square contact posts follow the 4.20 mm mating pitch. The latch projects 1.4 mm from the side by pins 5–8. Pin tips and latch slope are illustrative.

Rows marked ctLab are project footprints. All other rows are local adaptations of the named [KiCad 10 footprint libraries](https://gitlab.com/kicad/libraries/kicad-footprints) by KiCad library contributors. They retain the original footprint geometry and replace the missing stock model path. These adapted footprints retain [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) with the [KiCad design exception](https://www.kicad.org/libraries/license/). The STEP representations were created separately.

| STEP | Footprint source | Lead and pad positions | Approximate height above PCB (mm) |
| --- | --- | ---: | ---: |
| [Aries_06-600-2_Down](ctLab.3dshapes/Aries_06-600-2_Down.step) | ctLab | 6 | 6.86 below |
| [Aries_08-600-2_Down](ctLab.3dshapes/Aries_08-600-2_Down.step) | ctLab | 8 | 6.86 below |
| [SD_Hirose_DM1AA_SF_PEJ82](ctLab.3dshapes/SD_Hirose_DM1AA_SF_PEJ82.step) | Connector_Card | 16 | 3.1 |
| [DIN41612_B_2x32_Female_Vertical_THT](ctLab.3dshapes/DIN41612_B_2x32_Female_Vertical_THT.step) | Connector_DIN | 64 | 11.5 |
| [DIN41612_B_2x32_Male_Horizontal_THT](ctLab.3dshapes/DIN41612_B_2x32_Male_Horizontal_THT.step) | Connector_DIN | 64 | 8.5 |
| [Molex_Mini-Fit_Jr_5566-08A_2x04_P4.20mm_Vertical](ctLab.3dshapes/Molex_Mini-Fit_Jr_5566-08A_2x04_P4.20mm_Vertical.step) | Connector_Molex | 8 | 12.8 |
| [USB_B_Lumberg_2411_02_Horizontal](ctLab.3dshapes/USB_B_Lumberg_2411_02_Horizontal.step) | Connector_USB | 6 | 11 |
| [Converter_DCDC_TRACO_TBA2-xxxx_Dual_THT](ctLab.3dshapes/Converter_DCDC_TRACO_TBA2-xxxx_Dual_THT.step) | Converter_DCDC | 5 | 10.2 |
| [Fuse_Littelfuse_372_D8.50mm](ctLab.3dshapes/Fuse_Littelfuse_372_D8.50mm.step) | Fuse | 2 | 8 |
| [Fuseholder_Clip-5x20mm_Littelfuse_111_Inline_P20.00x5.00mm_D1.05mm_Horizontal](ctLab.3dshapes/Fuseholder_Clip-5x20mm_Littelfuse_111_Inline_P20.00x5.00mm_D1.05mm_Horizontal.step) | Fuse | 4 | 7.5 |
| [Potentiometer_Piher_PC-16_Single_Horizontal](ctLab.3dshapes/Potentiometer_Piher_PC-16_Single_Horizontal.step) | Potentiometer_THT | 3 | 17 |
| [Potentiometer_Piher_PT-10-V05_Vertical](ctLab.3dshapes/Potentiometer_Piher_PT-10-V05_Vertical.step) | Potentiometer_THT | 3 | 5 |
| [RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm](ctLab.3dshapes/RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm.step) | Rotary_Encoder | 7 | 20 |
| [Altech_AK100_1x02_P5.00mm](ctLab.3dshapes/Altech_AK100_1x02_P5.00mm.step) | TerminalBlock_Altech | 2 | 10 |
| [Altech_AK100_1x03_P5.00mm](ctLab.3dshapes/Altech_AK100_1x03_P5.00mm.step) | TerminalBlock_Altech | 3 | 10 |
| [Altech_AK100_1x04_P5.00mm](ctLab.3dshapes/Altech_AK100_1x04_P5.00mm.step) | TerminalBlock_Altech | 4 | 10 |
| [TerminalBlock_MetzConnect_Type175_RT02702HBLC_1x02_P7.50mm_Horizontal](ctLab.3dshapes/TerminalBlock_MetzConnect_Type175_RT02702HBLC_1x02_P7.50mm_Horizontal.step) | TerminalBlock_MetzConnect | 2 | 15 |
| [TerminalBlock_MetzConnect_Type175_RT02703HBLC_1x03_P7.50mm_Horizontal](ctLab.3dshapes/TerminalBlock_MetzConnect_Type175_RT02703HBLC_1x03_P7.50mm_Horizontal.step) | TerminalBlock_MetzConnect | 3 | 15 |
| [TerminalBlock_WAGO_236-102_1x02_P5.00mm_45Degree](ctLab.3dshapes/TerminalBlock_WAGO_236-102_1x02_P5.00mm_45Degree.step) | TerminalBlock_WAGO | 2 | 15 |
| [TestPoint_Keystone_5000-5004_Miniature](ctLab.3dshapes/TestPoint_Keystone_5000-5004_Miniature.step) | TestPoint | 1 | 4.6 |
| [BLOCK_FL6](ctLab.3dshapes/BLOCK_FL6.step) | ctLab | 8 | 22 |
| [D6C](ctLab.3dshapes/D6C.step) | ctLab | 4 | 7 |
| [DA101C](ctLab.3dshapes/DA101C.step) | ctLab | 4 | 6 |
| [EA_DIPS082](ctLab.3dshapes/EA_DIPS082.step) | ctLab | 14 | 9 |
| [EC350X](ctLab.3dshapes/EC350X.step) | ctLab | 2 | 9 |
| [EDAC_621_025](ctLab.3dshapes/EDAC_621_025.step) | ctLab | 27 | 12.55 |
| [EDAC_626_009](ctLab.3dshapes/EDAC_626_009.step) | ctLab | 11 | 12.55 |
| [EDAC_634_015](ctLab.3dshapes/EDAC_634_015.step) | ctLab | 17 | 12.55 |
| [Fastron_5RCC-4R7M](ctLab.3dshapes/Fastron_5RCC-4R7M.step) | ctLab | 2 | 19 |
| [HAHN_EI303](ctLab.3dshapes/HAHN_EI303.step) | ctLab | 6 | 23 |
| [HAHN_EI382](ctLab.3dshapes/HAHN_EI382.step) | ctLab | 6 | 29 |
| [HAHN_EI422](ctLab.3dshapes/HAHN_EI422.step) | ctLab | 6 | 33 |
| [HE721A0500](ctLab.3dshapes/HE721A0500.step) | ctLab | 8 | 6.2 |
| [ISA-A-H2](ctLab.3dshapes/ISA-A-H2.step) | ctLab | 4 | 16 |
| [Lorlin_CK1049](ctLab.3dshapes/Lorlin_CK1049.step) | ctLab | 13 | 40 |
| [RCJ-01X](ctLab.3dshapes/RCJ-01X.step) | ctLab | 4 | 11 |
| [RXEF010](ctLab.3dshapes/RXEF010.step) | ctLab | 2 | 8.5 |
| [Relay_Finder_41.61](ctLab.3dshapes/Relay_Finder_41.61.step) | ctLab | 8 | 15.7 |
| [SQP5_30.48mm](ctLab.3dshapes/SQP5_30.48mm.step) | ctLab | 2 | 10.8 |
| [TOTX177](ctLab.3dshapes/TOTX177.step) | ctLab | 3 | 10.5 |
| [Trimmer_RS_6mm](ctLab.3dshapes/Trimmer_RS_6mm.step) | ctLab | 2 | 5 |
| [XPort](ctLab.3dshapes/XPort.step) | ctLab | 10 | 13.6 |
