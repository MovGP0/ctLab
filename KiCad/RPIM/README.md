# RPIM · Mean Well IRM-30-5

[KiCad project](RPIM.kicad_pro) · [Schematic](RPIM.kicad_sch) · [PCB](RPIM.kicad_pcb) · [Pi 5 BOM](BOM.csv) · [Module drawing](../../datasheets/IRM-30.pdf#page=4) · [SolidCraft assembly](../../Mechanical/RPI/RPIM-Module.sc)

**Engineering prototype. Hold fabrication and mains operation pending [independent safety review](../RPI/README.md#power-and-safety-review).** This dedicated PCB accepts one Mean Well IRM-30-5. Use the PCB-mount version. The manufacturer drawing shows a bottom view. Local pad numbers 1, 2, 3 and 4 correspond to line, neutral, return and +5 V. Check the inrush limiter against the 45 A typical 230 V cold start.

![Pi 5 with Mean Well IRM-30-5](RPIM.png)

The carrier keeps the [RPI connectors, rack outline and host options](../RPI/README.md). Select Pi3B, Pi3Bplus or Pi4B for earlier hosts. Pi 3 supports host-only operation. PS1 uses integrated filtering. FS1, RT1, RV1 and FS2 remain provisional. See the [power comparison and test method](../RPIF/README.md#rspice-and-return-planes) and the [supply selection notes](../RPI/Supply-options.md).

RSpice results include [Waveshare](power/EFP-C6/supply.csv) and [Feather](power/EFP/supply.csv). For the shared RECOM and Mean Well PCB, use [RPIF](../RPIF/RPIF.kicad_pro).
