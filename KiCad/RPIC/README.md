# RPIC · Hi-Link HLK-30M05C

[KiCad project](RPIC.kicad_pro) · [Schematic](RPIC.kicad_sch) · [PCB](RPIC.kicad_pcb) · [Pi 5 BOM](BOM.csv) · [Module drawing](../../datasheets/HLK-30M05C.pdf#page=13) · [SolidCraft assembly](../../Mechanical/RPI/RPIC-Module.sc)

**Engineering prototype. Hold fabrication and mains operation pending [independent safety review](../RPI/README.md#power-and-safety-review).** This dedicated PCB accepts one Hi-Link HLK-30M05C. **Experimental GaN option.** The detailed [output table](../../datasheets/HLK-30M05C.pdf#page=6) marks this part under development and lists 5 A continuous, 6 A short-term. The case resembles HLK-30M05, but input positions and pitch differ. Local pads 1, 2, 3 and 4 correspond to line, neutral, return and +5 V. This prototype follows the internal EMI filter option on page 10, including a 10D561K MOV. Page 11 shows a different certification network. Obtain the released pin drawing and EMC conditions before proceeding.

![Pi 5 with Hi-Link HLK-30M05C](RPIC.png)

The carrier keeps the [RPI connectors, rack outline and host options](../RPI/README.md). Select Pi3B, Pi3Bplus or Pi4B for earlier hosts. Pi 3 supports host-only operation. PS1 uses integrated filtering. FS1, RT1, RV1 and FS2 remain provisional. See the [power comparison and test method](../RPIF/README.md#rspice-and-return-planes) and the [supply selection notes](../RPI/Supply-options.md).

RSpice results include [Waveshare](power/EFP-C6/supply.csv) and [Feather](power/EFP/supply.csv). For the shared RECOM and Mean Well PCB, use [RPIF](../RPIF/RPIF.kicad_pro).
