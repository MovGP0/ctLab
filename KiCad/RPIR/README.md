# RPIR · RECOM RACM30-05SK/277

[KiCad project](RPIR.kicad_pro) · [Schematic](RPIR.kicad_sch) · [PCB](RPIR.kicad_pcb) · [Pi 5 BOM](BOM.csv) · [Module drawing](../../datasheets/RACM30-K_277.pdf#page=10) · [SolidCraft assembly](../../Mechanical/RPI/RPIR-Module.sc)

**Engineering prototype. Hold fabrication and mains operation pending [independent safety review](../RPI/README.md#power-and-safety-review).** This dedicated PCB accepts one RECOM RACM30-05SK/277. The four pads follow the single-output top view. Pin 1 is neutral, pin 2 is line, pin 4 is return and pin 5 is +5 V. There is no pin 3. Check external protection against the internal fuse.

![Pi 5 with RECOM RACM30-05SK/277](RPIR.png)

The carrier keeps the [RPI connectors, rack outline and host options](../RPI/README.md). Select Pi3B, Pi3Bplus or Pi4B for earlier hosts. Pi 3 supports host-only operation. PS1 uses integrated filtering. FS1, RT1, RV1 and FS2 remain provisional. See the [power comparison and test method](../RPIF/README.md#rspice-and-return-planes) and the [supply selection notes](../RPI/Supply-options.md).

RSpice results include [Waveshare](power/EFP-C6/supply.csv) and [Feather](power/EFP/supply.csv). For the shared RECOM and Mean Well PCB, use [RPIF](../RPIF/RPIF.kicad_pro).
