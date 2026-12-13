# AD16-8 routing draft

The [article drawing](../../Attachements/komplementaeres-paar-291076-02.jpeg) places the ADC near the DIN connector on the solder side. U4, its SPI resistors R1, R4 and R16, pull-up R15 and capacitors C3 and C9 follow that pattern. C1 and C2 move slightly to clear the selected packages.

The eight PL2 inputs fan into U3 on B.Cu following `Layout/board_AD16-8.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The [article](../../ctLab/0713%20komplementaeres-paar-291076.md) describes the commercial card's component-side ground copper. This draft uses AGnd pours on both faces, six vias and short front crossovers. It requires a two-layer process.

Check the analogue return through CONN1, reference selection at JP2 and the [host connector assignments](../ADA-IO/README.md). Verify settling and calibrate the actual card before relying on its measurements.
