# Manual retrieval

All 159 source addresses have a local part, series or drawing reference. Two original documents would still help with qualification.

## HARTING 09022646825222 electrical data

The manufacturer product page for [HARTING 09022646825222](https://www.harting.com/en-US/p/DIN-Signal-B064FS-45C1-2-NFF-09022646825222) opened, but the standalone electrical datasheet for this exact suffix was unavailable. The supplied [drawing 0902264X825222, revision D](0902264X825222_100179617DRW031D.pdf) resolves the mechanical dimensions. Its original filename is `0902264X825222_100179617DRW031D.pdf`. The [base part PDF](Harting-09022646825.pdf) omits the NFF suffix.

For electrical qualification, obtain the exact NFF product datasheet and confirm the mating pair. This affects ADAIO.CONN1 through ADAIO.CONN5 and FPGA.CONN1 through FPGA.CONN3. See the [interface check](../KiCad/ADA-IO/README.md).

## FPGA.PL8 original card socket

The article specifies FPS009-2700-0. Searches returned equipment articles without an original mechanical drawing. Please look for the connector drawing with the recommended land pattern and board-edge location. [FPGA](../KiCad/FPGA/README.md) currently uses the [Hirose DM1AA-SF-PEJ(82) sheet](Hirose-DM1AA.pdf) as a placement alternative. The two parts have not been verified as interchangeable.
