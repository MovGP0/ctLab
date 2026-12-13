# DA12-8 routing draft

The [article drawing](../../Attachements/komplementaeres-paar-291076-03.jpeg) and `Layout/board_DA12-8.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) guide the output fanout and DIN connections. This layout uses the through-hole LTC1257. The alternative SMD pads shown on the commercial card are absent. Both layers carry AGnd pours. The layout uses 13 vias and front crossovers around the converter and hold circuits.

The [R11 calculation](r11.md) covers the 220 Ω population and the 100 Ω alternative. The [width report](../trace-widths/routed.csv) checks the 5.08 mm connection from R11 to U3. The U1-to-R11 side changes layers and needs separate review. Check settling and hold error with the intended scan timing and load.

Check [ADA-IO mating](../ADA-IO/README.md) and JP1 before assembly. The [FPGA connector restrictions](../FPGA/README.md) apply even where the connector fits mechanically.
