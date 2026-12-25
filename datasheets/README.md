# ctLab datasheets

The 31 KiCad board projects contain 1,861 component instances. Their fields point to 169 distinct source addresses after removing page anchors. The local archive has 166 different PDFs, including the [supplied HARTING NFF drawing](0902264X825222_100179617DRW031D.pdf) and a supplementary base part file. See [manual retrieval](MISSING.md). Shared documents are stored once. The [RPI8 tall socket specification](https://www.adafruit.com/product/1992) is a web listing. Verify the mated height and contact rating separately.

Find a designator in [components.csv](components.csv). Each row links a component or supplementary field to its local filename and original URL. [sources.csv](sources.csv) records the PDF source, page count and SHA-256 digest. The schematics retain their online links. PDFs are tracked alongside their checksums. Run `py datasheets/verify.py` from the repository root to check them, or add `--fetch` to restore missing files from the recorded URLs. Restore the user-supplied drawing and both Hi-Link manufacturer PDFs from Git. Restore ESP32-C6-LCD-1.47-mechanical.pdf from Git or extract it from the linked manufacturer archive. Hi-Link uses temporary download links. See the [module revision warning](../KiCad/RPI/README.md#module-revisions) before ordering. Verification uses Python 3.11 or newer.

An alternate may be an earlier edition or a catalogue covering the part. The Würth 6130xx11121 drawing gives the dimensions as a function of pin count. The SIBA catalogue covers the 5 × 20 mm FF 2.5 A part on page 26 and the Fair-Rite catalogue lists 2743005112 on page 42. A series reference does not certify the selected value, package, rating or suitability. Check the board notes before procurement.

| Document | Local file | Source | Projects |
| --- | --- | --- | --- |
| WE-970130324 | [WE-970130324.pdf](WE-970130324.pdf#page=1) | [source](https://www.we-online.com/components/products/datasheet/970130324.pdf) | EFP-C6 spacer trial |
| SCHROFF-60807-181 | [SCHROFF-60807-181.pdf](SCHROFF-60807-181.pdf#page=1) | [source](https://www.secomp.at/media/pdf/s26/26160711_en_data_2023.pdf) | RPI8 bracket trial |
| SCHROFF-Plug-in-Units | [SCHROFF-Plug-in-Units.pdf](SCHROFF-Plug-in-Units.pdf#page=44) | [source](https://www.nvent.com/sites/default/files/acquiadam_assets/2023-04/7_2_schroff_cat_plug_in_units_en.pdf) | RPI8 bracket trial |
| 150080RS75000 | [150080RS75000.pdf](150080RS75000.pdf) | [alternate](https://lu.ecsimple.com/files/6d/150080rs75000.pdf) | FPGA |
| 1N4001-4007 | [1N4001-4007.pdf](1N4001-4007.pdf) | [original](https://www.vishay.com/docs/88503/1n4001.pdf) | DCG, DCG-12, FPGA, IFP, OUT8 |
| 1N4148 | [1N4148.pdf](1N4148.pdf) | [original](https://www.vishay.com/docs/81857/1n4148.pdf) | ACV, ACV-MANUAL, AD16-8, DA12-8, DCG, DCG-12, DCG-FIX, DCP, DDS, EDL, IFP, TRMSC |
| 1N5400-5408 | [1N5400-5408.pdf](1N5400-5408.pdf) | [original](https://www.vishay.com/docs/88516/1n5400.pdf) | DCG, DCG-12, DIV, DIV-LM399, EDL |
| 61201021621 | [61201021621.pdf](61201021621.pdf) | [alternate](https://eu.ariat-tech.com/datasheet/75/61201021621.pdf) | ACV, AD16-8, ADA-IO, DA12-8, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, FPGA, IFP, OUT8, PM8, RPI, RPI8, RPIC, RPIF, RPIM, RPIR, SSR8 |
| 61201421621 | [61201421621.pdf](61201421621.pdf) | [alternate](https://al.ariat-tech.com/datasheet/67/61201421621.pdf) | ACV, ADA-IO, DCG, DCG-12, DCP, DDS, DIV, DIV-LM399, EDL, FPGA, IFP, JTAG, PS3-2 |
| 61201621621 | [61201621621.pdf](61201621621.pdf) | [alternate](https://pdf.icgoo.net/productinfo/allpdf/25dc6b57-b7c7-3f8e-a3ba-f1ea0c0a0f93.pdf) | ACV, ADC192, DDS, DIV, DIV-LM399, TRMSC |
| 61203421621 | [61203421621.pdf](61203421621.pdf) | [alternate](https://www.ariat-tech.de/datasheet/5e/61203421621.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| 61300111121 | [Wurth-6130xx11121.pdf](Wurth-6130xx11121.pdf) | [family](https://www.allelcoelec.pt/datasheets.8f/61300411121.pdf) | DCG-FIX |
| 61300211121 | [Wurth-6130xx11121.pdf](Wurth-6130xx11121.pdf) | [family](https://www.allelcoelec.pt/datasheets.8f/61300411121.pdf) | ACV, ACV-MANUAL, AD16-8, ADA-IO, ADC192, DA12-8, DCG, DCG-12, DCP, DDS, DIV, DIV-LM399, EDL, FPGA, IFP, IO8-32, JTAG, PS3-2, TRMSC |
| 61300311121 | [61300311121.pdf](61300311121.pdf) | [alternate](https://static.chipdip.ru/lib/557/DOC012557756.pdf) | ACV, ACV-MANUAL, DDS, TRMSC |
| 61300411121 | [Wurth-6130xx11121.pdf](Wurth-6130xx11121.pdf) | [family](https://www.allelcoelec.pt/datasheets.8f/61300411121.pdf) | ACV, ACV-MANUAL, ADC192 |
| 61300511121 | [Wurth-6130xx11121.pdf](Wurth-6130xx11121.pdf) | [family](https://www.allelcoelec.pt/datasheets.8f/61300411121.pdf) | EDL |
| 61300621121 | [Wurth-6130xx21121.pdf](Wurth-6130xx21121.pdf) | [family](https://datasheet.datasheetarchive.com/originals/dk/DKDS-9/165146.pdf) | IO8-32 |
| 61301021121 | [Wurth-6130xx21121.pdf](Wurth-6130xx21121.pdf) | [family](https://datasheet.datasheetarchive.com/originals/dk/DKDS-9/165146.pdf) | IO8-32 |
| 61300811121 | [Wurth-6130xx11121.pdf](Wurth-6130xx11121.pdf) | [family](https://www.allelcoelec.pt/datasheets.8f/61300411121.pdf) | ACV-MANUAL |
| 6N137 | [6N137.pdf](6N137.pdf) | [original](https://www.vishay.com/docs/84732/6n137_vo2601_vo2611.pdf) | ACV, ADA-IO, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, FPGA, IFP, RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| Abracon-AB | [Abracon-AB.pdf](Abracon-AB.pdf) | [original](https://abracon.com/Resonators/ab.pdf) | ACV, ADA-IO, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, FPGA |
| Abracon-ACO | [Abracon-ACO.pdf](Abracon-ACO.pdf) | [original](https://abracon.com/Oscillators/ACO.pdf) | ADC192, DDS |
| Abracon-ACOL | [Abracon-ACOL.pdf](Abracon-ACOL.pdf) | [original](https://abracon.com/Oscillators/ACOL.pdf) | FPGA |
| AD7541A | [AD7541A.pdf](AD7541A.pdf) | [alternate](https://www.silicon-ark.co.uk/datasheets/ad7541a-datasheet-analog-devices.pdf) | DDS |
| AD9833 | [AD9833.pdf](AD9833.pdf) | [alternate](https://cdn.sparkfun.com/assets/7/7/0/e/b/AD9833_Datasheet.pdf) | DDS |
| ALPS-EC11E | [ALPS-EC11E.pdf](ALPS-EC11E.pdf) | [original](https://tech.alpsalpine.com/cms.media/product_catalog_ec_01_ec11e_en_611f078659.pdf) | EFP, EFP-C6, PM8 |
| Altech-AK100 | [Altech-AK100.pdf](Altech-AK100.pdf#page=3) | [alternate](https://atta.szlcsc.com/upload/public/pdf/source/20240726/88C12729B409E9A31F52184953DC4B47.pdf) | DCG, DCG-12, DCP, EDL, OUT8, SSR8 |
| Aries-12032 | [Aries-12032.pdf](Aries-12032.pdf) | [alternate](https://www.ocean-components.kr/datasheet/3d-14-600-10.pdf) | DCG-FIX |
| ATmega168 | [ATmega168.pdf](ATmega168.pdf) | [original](https://ww1.microchip.com/downloads/en/DeviceDoc/Atmel-2545-8-bit-AVR-Microcontroller-ATmega48-88-168_Summary.pdf) | ACV |
| ATmega32 | [ATmega32.pdf](ATmega32.pdf) | [original](https://ww1.microchip.com/downloads/en/devicedoc/doc2503.pdf) | ADA-IO, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL |
| ATmega644 | [ATmega644.pdf](ATmega644.pdf) | [original](https://ww1.microchip.com/downloads/en/DeviceDoc/doc2593.pdf) | FPGA |
| B80C1500R | [B80C1500R.pdf](B80C1500R.pdf) | [original](https://bg-electronics.de/datenblaetter/Dioden/B80C1500R.pdf) | DCP, IFP, PS3-2 |
| BAT48 | [BAT48.pdf](BAT48.pdf) | [original](https://www.st.com/resource/en/datasheet/bat48.pdf) | JTAG |
| BC337 | [BC337.pdf](BC337.pdf) | [alternate](https://www.onsemi.com/pdf/datasheet/bc337-fsc-d.pdf) | DCP, DDS, EDL |
| BC547-BC550 | [BC547-BC550.pdf](BC547-BC550.pdf) | [original](https://www.onsemi.com/download/data-sheet/pdf/bc550-d.pdf) | ACV, ACV-MANUAL, DCG, DCG-12, DCG-FIX, DIV, DIV-LM399, EDL |
| BC556 | [BC556.pdf](BC556.pdf) | [original](https://www.onsemi.com/download/data-sheet/pdf/bc556b-d.pdf) | DCG, DCG-12 |
| BD243C | [BD243C.pdf](BD243C.pdf) | [original](https://www.onsemi.com/download/data-sheet/pdf/bd243c-d.pdf) | DCG, DCG-12 |
| BD249C | [BD249C.pdf](BD249C.pdf) | [original](https://bourns.com/docs/technical-documents/obsolete-parts/bd249-bd249a-bd249b-bd249c.pdf) | DCP |
| BD437 | [BD438.pdf](BD438.pdf) | [original](https://www.st.com/resource/en/datasheet/bd437.pdf) | DDS |
| BD438 | [BD438.pdf](BD438.pdf) | [original](https://www.st.com/resource/en/datasheet/bd438.pdf) | DDS |
| BD675 | [BD675.pdf](BD675.pdf) | [original](https://www.onsemi.com/download/data-sheet/pdf/bd675-d.pdf) | DCG, DCG-12 |
| BDX53C | [BDX53C.pdf](BDX53C.pdf) | [original](https://www.st.com/resource/en/datasheet/bdx53c.pdf) | OUT8 |
| BLOCK-FL6-15 | [BLOCK-FL6-15.pdf](BLOCK-FL6-15.pdf) | [original](https://www.block.eu/fileadmin/2c9ee487807da57101809a35c7231c40.FL_6_15_EN.pdf) | IFP, PS3-2 |
| BLOCK-FL6-6 | [BLOCK-FL6-6.pdf](BLOCK-FL6-6.pdf) | [original](https://www.block.eu/fileadmin/2c9ee4878d2a45ce018d323c9ed33421.Datenblatt_FL_6_6.pdf) | PS3-2 |
| BLOCK-FL6-9 | [BLOCK-FL6-9.pdf](BLOCK-FL6-9.pdf) | [original](https://www.block.eu/fileadmin/2c9ee487807da57101809a3668e3330f.FL_6_9_EN.pdf) | IFP |
| Bourns-3296 | [Bourns-3296.pdf](Bourns-3296.pdf) | [original](https://www.bourns.com/docs/Product-Datasheets/3296.pdf) | ACV, ACV-MANUAL, AD16-8, ADC192, DA12-8, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, TRMSC |
| Bourns-4600X | [Bourns-4600X.pdf](Bourns-4600X.pdf) | [original](https://www.bourns.com/docs/Product-Datasheets/4600x.pdf) | DCG, DCG-12, EDL |
| BS170 | [BS170.pdf](BS170.pdf) | [original](https://www.onsemi.com/download/data-sheet/pdf/bs170-d.pdf) | DCG, DCG-12, DDS, EDL |
| CNY17 | [CNY17.pdf](CNY17.pdf) | [original](https://www.vishay.com/docs/83606/cny17.pdf) | DCG, DCG-12 |
| CS5381 | [CS5381.pdf](CS5381.pdf) | [original](https://statics.cirrus.com/pubs/proDatasheet/CS5381_F3.pdf) | ADC192 |
| CS8406 | [CS8406.pdf](CS8406.pdf) | [original](https://static.qobuz.com/info/IMG/pdf/CS8406_F5.pdf) | ADC192 |
| D-CRCW | [D-CRCW.pdf](D-CRCW.pdf) | [original](https://www.vishay.com/docs/20008/dcrcw.pdf) | ACV, AD16-8, ADC192, DCG, DCP, DIV, DIV-LM399, EFP, EFP-C6, FPGA, RPI, RPI8, RPIC, RPIF, RPIM, RPIR, TRMSC |
| D6C | [D6C.pdf](D6C.pdf) | [original](https://docs.rs-online.com/9eaa/0900766b81403991.pdf) | PM8 |
| DA100 | [DA100.pdf](DA100.pdf) | [alternate](https://atta.szlcsc.com/upload/public/pdf/source/20230811/53AEE0692FB4E501A91F814CF55B43D1.pdf) | ADC192 |
| DG411-413 | [DG411-413.pdf](DG411-413.pdf) | [original](https://www.vishay.com/docs/61564/dg411.pdf) | DCG, DCG-12 |
| DG417-DG419 | [DG417-DG419.pdf](DG417-DG419.pdf) | [original](https://www.vishay.com/docs/70051/dg417.pdf) | ACV, ACV-MANUAL, DIV, DIV-LM399, EDL, TRMSC |
| DG508B-DG509B | [DG508B-DG509B.pdf](DG508B-DG509B.pdf) | [original](https://www.vishay.com/docs/64821/dg508b.pdf) | ACV, ACV-MANUAL, AD16-8, DA12-8, DCG, DCG-12, EDL |
| EA-DIPS082 | [EA-DIPS082.pdf](EA-DIPS082.pdf) | [original](https://www.lcd-module.de/eng/pdf/doma/dips082e.pdf) | PM8 |
| EC350X | [EC350X.pdf](EC350X.pdf) | [alternate](https://www.melchionielectronics.com/media/53/bb/f9/1759169767/404024005_tdk_b88069x0810s102.pdf) | DIV, DIV-LM399 |
| EDAC-621-622 | [EDAC-621-622.pdf](EDAC-621-622.pdf) | [original](https://files.edac.net/edac/content/series/og/English/EDAC%20621%20622%20Series%20D-sub%20Connectors%20English%20Ordering%20Guide.pdf) | JTAG |
| EDAC-625-626 | [EDAC-625-626.pdf](EDAC-625-626.pdf) | [original](https://files.edac.net/edac/content/series/og/English/EDAC%20625%20626%20Series%20D-sub%20Connectors%20English%20Ordering%20Guide.pdf) | IFP |
| EDAC-633-634 | [EDAC-633-634.pdf](EDAC-633-634.pdf) | [original](https://files.edac.net/edac/content/series/og/English/EDAC%20633%20634%20Series%20D-sub%20Connectors%20English%20Ordering%20Guide.pdf) | FPGA |
| Fair-Rite-2743005112 | [Fair-Rite-2743005112.pdf](Fair-Rite-2743005112.pdf#page=42) | [alternate](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20%28converters%29/Fair-Rite_Ferrite-Catalog_%5Bed-1729485%5D.pdf) | EDL |
| Fastron-5RCC | [Fastron-5RCC.pdf](Fastron-5RCC.pdf) | [original](https://fastrongroup.com/wp-content/uploads/2026/07/5RCC.pdf) | EDL |
| FHV-Axial | [FHV-Axial.pdf](FHV-Axial.pdf) | [original](https://www.vishay.com/docs/68039/fhv-axial.pdf) | DIV, DIV-LM399 |
| Finder-41 | [Finder-41.pdf](Finder-41.pdf) | [original](https://cdn.findernet.com/app/uploads/S41DE.pdf) | DCP |
| FT232R | [FT232R.pdf](FT232R.pdf) | [alternate](https://cdn.velleman.eu/downloads/29/infosheets/ft232r_datasheet.pdf) | IFP |
| GBU6 | [GBU6.pdf](GBU6.pdf) | [original](https://www.vishay.com/docs/88615/gbu6a.pdf) | DCP |
| HAHN-EI | [HAHN-EI.pdf](HAHN-EI.pdf) | [original](https://www.annapol.eu/documents/cddf32c2cf114f74ebbd7040877865ea/Hahn-D.pdf) | DCP, PS3-2 |
| Harting-09021646951 | [Harting-09021646951.pdf](Harting-09021646951.pdf#page=3) | [alternate](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20%28converters%29/DIN41612%20-%20Connector%20-%20HARTING.pdf) | AD16-8, DA12-8, IO8-32 |
| Harting-09022646825222 | [0902264X825222_100179617DRW031D.pdf](0902264X825222_100179617DRW031D.pdf) | Supplied drawing 0902264X825222 rev D | ADA-IO, FPGA |
| Harting-09022646825 | [Harting-09022646825.pdf](Harting-09022646825.pdf) | [supplement](https://www.evg.de/media/files_public/e84366a9c366b8c3b933394bebf678b3/Harting_FEDERLEISTE-09_02_264_6825-103.pdf) | ADA-IO, FPGA |
| HCF4094 | [HCF4094.pdf](HCF4094.pdf) | [original](https://www.st.com/resource/en/datasheet/hcf4094.pdf) | DDS |
| HE700 | [HE700.pdf](HE700.pdf) | [original](https://media.digikey.com/pdf/Data%20Sheets/Hamlin%20PDFs/HE700%20Series.pdf) | ACV, ACV-MANUAL, DIV, DIV-LM399 |
| Hirose-DM1AA | [Hirose-DM1AA.pdf](Hirose-DM1AA.pdf) | [original](https://datasheet.octopart.com/DM1AA-SF-PEJ-Hirose-datasheet-62290574.pdf) | FPGA |
| IRF540 | [IRF540.pdf](IRF540.pdf) | [original](https://www.vishay.com/docs/91021/irf540.pdf) | DCG, DCG-12, EDL |
| IRFZ44 | [IRFZ44.pdf](IRFZ44.pdf) | [original](https://www.vishay.com/docs/91291/irfz44.pdf) | EDL |
| Isabellenhuette-A-H | [Isabellenhuette-A-H.pdf](Isabellenhuette-A-H.pdf) | [original](https://www.isabellenhuette.com/hubfs/143808517/files/Data%20sheets/A-H.pdf) | DIV, DIV-LM399 |
| KEMET-T35X | [KEMET-T35X.pdf](KEMET-T35X.pdf) | [alternate](https://datasheet.lcsc.com/datasheet/pdf/49aaf7d5585472b088667ff64980f40e.pdf) | ACV, ACV-MANUAL, AD16-8, ADA-IO, ADC192, DA12-8, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, FPGA, PM8, TRMSC |
| Keystone-5000 | [Keystone-5000.pdf](Keystone-5000.pdf) | [alternate](https://cdn.soselectronic.com/productdata/68/79/93658532/keystone-5000-5000.pdf) | DDS, EDL, TRMSC |
| L78 | [L78.pdf](L78.pdf) | [original](https://www.st.com/resource/en/datasheet/l78.pdf) | DCP, IFP, PS3-2 |
| L78L | [L78L.pdf](L78L.pdf) | [original](https://www.st.com/resource/en/datasheet/l78l.pdf) | ADC192, TRMSC |
| L79 | [L79.pdf](L79.pdf) | [original](https://www.st.com/resource/en/datasheet/l79.pdf) | DCP, IFP, PS3-2 |
| Lantronix-XPort | [Lantronix-XPort.pdf](Lantronix-XPort.pdf) | [original](https://cdn.lantronix.com/wp-content/uploads/pdf/900-310M_XPort_IG_10042022.pdf) | IFP |
| LF33 | [LF33.pdf](LF33.pdf) | [original](https://www.st.com/resource/en/datasheet/cd00000546.pdf) | FPGA, IFP |
| LF411 | [LF411.pdf](LF411.pdf) | [original](https://www.ti.com/lit/gpn/lf411) | DCG, DCG-12, DCG-FIX, DIV, DIV-LM399, EDL, TRMSC |
| LF412 | [LF412.pdf](LF412.pdf) | [original](https://www.ti.com/lit/ds/symlink/lf412-n.pdf) | ACV, ACV-MANUAL, DCG, DCG-12 |
| Littelfuse-111 | [Littelfuse-111.pdf](Littelfuse-111.pdf) | [alternate](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20%28converters%29/01110505Z_Fuse_%28Littelfuse%29.pdf) | DCP |
| Littelfuse-215 | [Littelfuse-215.pdf](Littelfuse-215.pdf) | [alternate](https://storage.googleapis.com/mauser-public-images/prod_description_document%2F2023%2F233%2Fe0442efa7565106a6a5dce8e0320d148_littelfuse_fuse_215_series.pdf) | DCP |
| Littelfuse-372 | [Littelfuse-372.pdf](Littelfuse-372.pdf) | [alternate](https://media.digikey.com/pdf/Data%20Sheets/Littelfuse%20PDFs/372_Series.pdf) | PS3-2, RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| LM2940 | [LM2940.pdf](LM2940.pdf) | [original](https://www.ti.com/lit/ds/symlink/lm2940c.pdf) | PS3-2 |
| LM317 | [LM317.pdf](LM317.pdf) | [original](https://www.ti.com/lit/ds/symlink/lm317.pdf) | FPGA |
| LM358 | [LM358.pdf](LM358.pdf) | [original](https://www.ti.com/lit/ds/symlink/lm358.pdf) | TRMSC |
| LM399 | [LM399.pdf](LM399.pdf) | [alternate](https://atta.szlcsc.com/upload/public/pdf/source/20211213/0A0C2582CEBA135D310FDF94621CB233.pdf) | DIV, DIV-LM399 |
| LM75B | [LM75B.pdf](LM75B.pdf) | [original](https://www.ti.com/lit/ds/symlink/lm75b.pdf) | DCP, EDL |
| Lorlin-CK | [Lorlin-CK.pdf](Lorlin-CK.pdf) | [original](https://www.mantech.co.za/Datasheets/Products/CK-SERIES_LORLIN.pdf) | ACV-MANUAL |
| LT1019 | [LT1019.pdf](LT1019.pdf) | [alternate](https://atta.szlcsc.com/upload/public/pdf/source/20200628/C661964_379B65305943895FE666C2EC4965DC3C.pdf) | AD16-8, DCG, DIV, DIV-LM399, EDL |
| LTC1257 | [LTC1257.pdf](LTC1257.pdf) | [alternate](https://cdn.promelec.ru/upload/datasheet/0/c/LTC1257.pdf) | DA12-8, DCG-12, DDS |
| LTC1655 | [LTC1655.pdf](LTC1655.pdf) | [alternate](https://datasheet.octopart.com/LTC1655LIS8%23PBF-Linear-Technology-datasheet-8565081.pdf) | DCG |
| LTC1864-1865 | [LTC1864-1865.pdf](LTC1864-1865.pdf) | [alternate](https://datasheet.lcsc.com/datasheet/pdf/808a4d96e715d07ed6ab6cabad4ad6a3.pdf) | AD16-8, DCG, EDL |
| LTC1967 | [LTC1967.pdf](LTC1967.pdf) | [alternate](https://pdf.data.kynix.com/r/datasheet/pid_4820741_ltc1967cms823pbf-analog-devices-datasheet-14357765.pdf) | ACV, TRMSC |
| LTC2400 | [LTC2400.pdf](LTC2400.pdf) | [alternate](https://static.chipdip.ru/lib/329/DOC030329490.pdf) | DIV, DIV-LM399 |
| LTC8043 | [LTC8043.pdf](LTC8043.pdf) | [alternate](https://www.infinity-semiconductor.com/datasheet/83-LTC8043FS8-TRPBF.pdf) | EDL |
| Lumberg-2411-02 | [Lumberg-2411-02.pdf](Lumberg-2411-02.pdf) | [original](https://downloads.lumberg.com/datenblaetter/en/2411_02.pdf) | IFP |
| MAX232 | [MAX232.pdf](MAX232.pdf) | [original](https://www.ti.com/lit/ds/symlink/max232.pdf) | IFP |
| MBS-Precision | [MBS-Precision.pdf](MBS-Precision.pdf) | [original](https://www.vishay.com/docs/28767/mbsmapre.pdf) | AD16-8, DA12-8, DIV, DIV-LM399 |
| Metz-863710 | [Metz-863710.pdf](Metz-863710.pdf) | [original](https://www.metz-connect.com/externalfiles/311751/863710.PDF) | DCP, IFP, PS3-2, RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| Molex-0039281083 | [Molex-0039281083.pdf](Molex-0039281083.pdf) | [alternate](https://static.chipdip.ru/lib/209/DOC036209262.pdf) | DCG, DCG-12, DCP |
| MRS16-MRS25 | [MRS16-MRS25.pdf](MRS16-MRS25.pdf) | [original](https://www.vishay.com/docs/28724/mrs16m25.pdf) | ACV, ACV-MANUAL, AD16-8, ADA-IO, ADC192, DA12-8, DCG, DCG-12, DCG-FIX, DCP, DDS, DIV, DIV-LM399, EDL, IFP, IO8-32, JTAG, OUT8, PM8, RPI, SSR8, TRMSC |
| NE5532 | [NE5532.pdf](NE5532.pdf) | [original](https://www.ti.com/lit/ds/symlink/ne5532.pdf) | ACV, ACV-MANUAL, ADC192, DCG, DCG-12, DDS |
| NE5534 | [NE5534.pdf](NE5534.pdf) | [original](https://www.ti.com/lit/ds/symlink/ne5534.pdf) | DDS, TRMSC |
| Omron-G5V1 | [Omron-G5V1.pdf](Omron-G5V1.pdf) | [original](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5v_1.pdf) | DDS |
| Omron-G5V2 | [Omron-G5V2.pdf](Omron-G5V2.pdf) | [original](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5v_2.pdf) | DDS, DIV, DIV-LM399 |
| OP07 | [OP07.pdf](OP07.pdf) | [alternate](https://media.digikey.com/pdf/Data%20Sheets/Analog%20Devices%20PDFs/OP07.pdf) | DCG, DCG-12, TRMSC |
| OP27 | [OP27.pdf](OP27.pdf) | [alternate](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2025/01/4021493.pdf) | DDS, DIV, DIV-LM399, EDL |
| OPA2107 | [OPA2107.pdf](OPA2107.pdf) | [original](https://www.ti.com/lit/ds/symlink/opa2107.pdf) | AD16-8 |
| OPA2277 | [OPA2277.pdf](OPA2277.pdf) | [original](https://www.ti.com/lit/ds/symlink/opa2277.pdf) | EDL |
| Panasonic-AAB8000COL87 | [Panasonic-AAB8000COL87.pdf](Panasonic-AAB8000COL87.pdf) | [original](https://industrial.panasonic.com/cdbs/www-data/pdf/AAB8000/AAB8000COL87.pdf) | ACV-MANUAL |
| Panasonic-Aluminum-Catalog | [Panasonic-Aluminum-Catalog.pdf](Panasonic-Aluminum-Catalog.pdf) | [original](https://industrial.panasonic.com/content/data/CP/PDF/S_Alm_A_cap_catalog_e.pdf) | ACV, ACV-MANUAL, ADC192, DA12-8, DCG, DCG-12, DCP, DDS, DIV, DIV-LM399, EDL, IFP, PS3-2, RPI, RPI8, RPIC, RPIF, RPIM, RPIR, TRMSC |
| PCA9554 | [PCA9554.pdf](PCA9554.pdf) | [original](https://www.nxp.com/docs/en/data-sheet/PCA9554_9554A.pdf) | ADC192, IO8-32 |
| PCA9555 | [PCA9555.pdf](PCA9555.pdf) | [original](https://www.nxp.com/docs/en/data-sheet/PCA9555.pdf) | PM8 |
| Piher-PC16 | [Piher-PC16.pdf](Piher-PC16.pdf) | [alternate](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2022/04/Datasheet-1163773.pdf) | ACV, ACV-MANUAL |
| Piher-PT10 | [Piher-PT10.pdf](Piher-PT10.pdf) | [original](https://datasheet.octopart.com/PT10LV10-104A2020-Piher-datasheet-141422515.pdf) | PM8 |
| PR01-03 | [PR01-03.pdf](PR01-03.pdf) | [original](https://www.vishay.com/docs/28729/pr010203.pdf) | DCG, DCG-12, DIV, DIV-LM399, EDL |
| RCJ-01X | [RCJ-01X.pdf](RCJ-01X.pdf) | [alternate](https://datasheet.lcsc.com/datasheet/pdf/3b52f5365561774955d53a71be37fb0b.pdf) | ACV, ACV-MANUAL |
| RS-Trimmer-6mm | [RS-Trimmer-6mm.pdf](RS-Trimmer-6mm.pdf) | [original](https://docs.rs-online.com/8751/A700000008553784.pdf) | ACV, ACV-MANUAL, TRMSC |
| RXEF | [RXEF.pdf](RXEF.pdf) | [alternate](https://robu-prod-media.s3.ap-south-1.amazonaws.com/uploads/2024/06/3296311.0.pdf) | DDS |
| S102S02-S202S02 | [S102S02-S202S02.pdf](S102S02-S202S02.pdf) | [original](https://media.digikey.com/pdf/Data%20Sheets/Sharp%20PDFs/S102%2C202S02.pdf) | SSR8 |
| SIBA-FF-5x20 | [SIBA-FF-5x20.pdf](SIBA-FF-5x20.pdf#page=26) | [alternate](https://files.kempstoncontrols.com/files/aded3c1673268b3897bdacf2405b03b0/70-006-02%2F4A.pdf) | DIV, DIV-LM399 |
| SMCC | [SMCC.pdf](SMCC.pdf) | [original](https://www.triopak.fi/files/product/Fastron/SMCC.pdf) | ACV, ACV-MANUAL, AD16-8, ADA-IO, DA12-8, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, IFP |
| SN74HC125 | [SN74HC125.pdf](SN74HC125.pdf) | [original](https://www.ti.com/lit/ds/symlink/sn74hc125.pdf) | JTAG |
| Spartan3-DS099 | [Spartan3-DS099.pdf](Spartan3-DS099.pdf) | [original](https://www-wjp.cs.uni-saarland.de/lehre/hadeprak/block_ss13/Upload/ds099%20-%20Spartan-3%20FPGA%20Family%20Data%20Sheet.pdf) | FPGA |
| SQP | [SQP.pdf](SQP.pdf) | [original](https://www.casa.co.nz/resistors/wirewound/SQP-ASJ-DataSheet_2p.pdf) | DCG, DCG-12, EDL |
| TIL195-196 | [TIL195-196.pdf](TIL195-196.pdf) | [original](https://lh.pe/file/TIL195.pdf) | OUT8 |
| TL072 | [TL072.pdf](TL072.pdf) | [original](https://www.ti.com/lit/ds/symlink/tl072.pdf) | DA12-8 |
| TL074 | [TL074.pdf](TL074.pdf) | [original](https://www.ti.com/lit/ds/symlink/tl074.pdf) | DA12-8 |
| TOTX177 | [TOTX177.pdf](TOTX177.pdf) | [original](https://www.kyohritsu.com/eclib/OTHER/DATASHEET/totx177x.pdf) | ADC192 |
| Traco-TBA2 | [Traco-TBA2.pdf](Traco-TBA2.pdf) | [alternate](https://www.traco-powers.com/files/a5/tba-2-0522.pdf) | ACV-MANUAL |
| ULN2803A | [ULN2803A.pdf](ULN2803A.pdf) | [original](https://www.st.com/resource/en/datasheet/uln2803a.pdf) | DIV, DIV-LM399 |
| Vishay-D | [Vishay-D.pdf](Vishay-D.pdf) | [original](https://www.vishay.com/docs/28549/dseries.pdf) | ACV, ACV-MANUAL, ADA-IO, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, TRMSC |
| Vishay-K | [Vishay-K.pdf](Vishay-K.pdf) | [original](https://www.vishay.com/docs/45171/kseries.pdf) | ACV, ACV-MANUAL, AD16-8, ADA-IO, ADC192, DA12-8, DCG, DCG-12, DCG-FIX, DCP, DDS, DIV, DIV-LM399, EDL, IFP, IO8-32, JTAG, PM8, PS3-2, TRMSC |
| Vishay-VY1 | [Vishay-VY1.pdf](Vishay-VY1.pdf) | [original](https://www.vishay.com/docs/28537/vy1series.pdf) | DCP |
| VJ-Commercial | [VJ-Commercial.pdf](VJ-Commercial.pdf) | [original](https://www.vishay.com/docs/45199/vjcommercialseries.pdf) | ACV, AD16-8, ADC192, DCG, DCP, DDS, DIV, DIV-LM399, EDL, EFP, EFP-C6, FPGA, RPI, RPI8, RPIC, RPIF, RPIM, RPIR, TRMSC |
| WAGO-236-102 | [WAGO-236-102.pdf](WAGO-236-102.pdf) | [alternate](https://datasheet.octopart.com/236-102-WAGO-datasheet-164887760.pdf) | DIV, DIV-LM399 |
| WIMA-FKP2 | [WIMA-FKP2.pdf](WIMA-FKP2.pdf) | [original](https://www.wima.de/wp-content/uploads/media/e_WIMA_FKP_2.pdf) | DIV, DIV-LM399 |
| WIMA-MKS2 | [WIMA-MKS2.pdf](WIMA-MKS2.pdf) | [original](https://www.wima.de/wp-content/uploads/media/e_WIMA_MKS_2.pdf) | ACV, ACV-MANUAL, AD16-8, ADC192, DA12-8, DCG, DCG-12, DDS, DIV, DIV-LM399, IO8-32, TRMSC |
| WIMA-MKS4 | [WIMA-MKS4.pdf](WIMA-MKS4.pdf) | [original](https://www.wima.de/wp-content/uploads/media/e_WIMA_MKS_4.pdf) | ACV, ACV-MANUAL, TRMSC |
| WP710A10GD | [WP710A10GD.pdf](WP710A10GD.pdf) | [original](https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10GD.pdf) | DCG, DCG-12, PM8, TRMSC |
| WP710A10ID | [WP710A10ID.pdf](WP710A10ID.pdf) | [original](https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10ID.pdf) | ACV, ADA-IO, DCG, DCG-12, DDS, DIV, DIV-LM399, EDL, FPGA, OUT8, PM8, SSR8, TRMSC |
| WP710A10YD | [WP710A10YD.pdf](WP710A10YD.pdf) | [original](https://www.kingbrightusa.com/images/catalog/SPEC/WP710A10YD.pdf) | DCG, DCG-12 |
| ZPD | [ZPD.pdf](ZPD.pdf) | [original](https://diotec.com/request/datasheet/zpd1.pdf) | ADC192, DCG, DCG-12, EDL |
| Adafruit-5483 | [Adafruit-5483.pdf](Adafruit-5483.pdf) | [original](https://cdn-learn.adafruit.com/downloads/pdf/adafruit-esp32-s3-tft-feather.pdf) | EFP |
| B82722A | [B82722A.pdf](B82722A.pdf) | [original](https://www.tdk-electronics.tdk.com/inf/30/db/ind_2008/b82722a_j.pdf) | RPI |
| HLK-30M05 | [HLK-30M05.pdf](HLK-30M05.pdf) | [original](https://www.hlktech.com/en/Goods-332.html) | RPI |
| HLK-30M05-legacy | [HLK-30M05-legacy.pdf](HLK-30M05-legacy.pdf) | [alternate](https://datasheet.lcsc.com/datasheet/pdf/b472483c01a570ba1643b9c343910a38.pdf?productCode=C2761168) | RPI |
| JST-XH | [JST-XH.pdf](JST-XH.pdf) | [original](https://www.jst.com/wp-content/uploads/2021/01/eXH.pdf) | EFP, EFP-C6, RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| Kemet-R463I333000N0M | [Kemet-R463I333000N0M.pdf](Kemet-R463I333000N0M.pdf) | [original](https://search.kemet.com/component-documentation/download/specsheet/R463I333000N0M) | RPI |
| MF72 | [MF72.pdf](MF72.pdf) | [original](https://www.cantherm.com/wp-content/uploads/2018/08/MF72_AUG_2018.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| MOV10D | [MOV10D.pdf](MOV10D.pdf) | [original](https://www.bourns.com/docs/Product-Datasheets/MOV10D.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| RPi3B-mechanical | [RPi3B-mechanical.pdf](RPi3B-mechanical.pdf) | [original](https://pip-assets.raspberrypi.com/categories/520-raspberry-pi-3-model-b/documents/RP-008335-DS-1-raspberry-pi-3-b-mechanical-drawing.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| RPi3Bplus-mechanical | [RPi3Bplus-mechanical.pdf](RPi3Bplus-mechanical.pdf) | [original](https://pip-assets.raspberrypi.com/categories/532-raspberry-pi-3-model-b-plus/documents/RP-008337-DS-2-raspberry-pi-3-b-plus-mechanical-drawing.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| RPi4B-mechanical | [RPi4B-mechanical.pdf](RPi4B-mechanical.pdf) | [original](https://pip-assets.raspberrypi.com/categories/545-raspberry-pi-4-model-b/documents/RP-008343-DS-1-raspberry-pi-4-mechanical-drawing.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| RPi5-mechanical | [RPi5-mechanical.pdf](RPi5-mechanical.pdf) | [original](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008347-DS-1-raspberry-pi-5-mechanical-drawing.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| RPi5-power | [RPi5-power.pdf](RPi5-power.pdf) | [original](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| SN74LVC1G07 | [SN74LVC1G07.pdf](SN74LVC1G07.pdf) | [original](https://www.ti.com/lit/ds/symlink/sn74lvc1g07.pdf) | RPI, RPI8, RPIC, RPIF, RPIM, RPIR |
| SS34 | [SS34.pdf](SS34.pdf) | [original](https://www.vishay.com/docs/88751/ss32.pdf) | EFP, EFP-C6 |
| Samtec-SSW | [Samtec-SSW.pdf](Samtec-SSW.pdf) | [original](https://suddendocs.samtec.com/prints/ssw-1xx-xx-xxx-x-xx-xxx-xx-mkt.pdf) | EFP, EFP-C6, RPI |
| ESP32-C6-LCD-1.47 | [ESP32-C6-LCD-1.47.pdf](ESP32-C6-LCD-1.47.pdf) | [manufacturer](https://files.waveshare.com/wiki/ESP32-C6-LCD-1.47/ESP32-C6-LCD-1.47_schemetics.pdf) | EFP-C6 |
| ESP32-C6-LCD-1.47-mechanical | [ESP32-C6-LCD-1.47-mechanical.pdf](ESP32-C6-LCD-1.47-mechanical.pdf) | [manufacturer archive](https://files.waveshare.com/wiki/ESP32-C6-LCD-1.47/ESP32-C6-LCD-1.47-3D_Drawing.rar) | EFP-C6 |
| HLK-30M05C | [HLK-30M05C.pdf](HLK-30M05C.pdf) | [manufacturer](https://www.hlktech.com/en/Goods-331.html) | RPIC |
| IRM-30 | [IRM-30.pdf](IRM-30.pdf) | [manufacturer](https://www.meanwell.com/Upload/PDF/IRM-30/IRM-30-SPEC.PDF) | RPI8, RPIF, RPIM |
| RACM30-K_277 | [RACM30-K_277.pdf](RACM30-K_277.pdf) | [manufacturer](https://recom-power.com/pdf/Powerline_AC-DC/RACM30-K_277.pdf) | RPI8, RPIF, RPIR |
