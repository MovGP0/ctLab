# Parallel-port JTAG adapter

The wiring follows `Schematics/schem_FPGA-JTAG.pdf` in the [Heise ct-Lab archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The parts list and component layout appear on p. 191 of c’t 16/2008. Use **74HC125** for both buffers. The Xilinx PC III six-pin connector numbering differs from this board's 14-way header.

| Signal | CONN5 pin | Adapter | PL9 → FPGA.PL7 |
| --- | ---: | --- | ---: |
| TMS | 4 | R56, U8C, R51 | 4 |
| TCK | 3 | R55, U8B, R57 | 6 |
| TDO return | 13 | R64, U9A, R62 | 8 |
| TDI | 2 | R53, U8A, R58 | 10 |

Pin 5 of CONN5 enables the three outgoing buffers low through R60. Pin 6 enables U8D low through R61, pulling the return node low. U9A always reads that node. U9B through U9D have grounded inputs and disabled outputs. Pin 15 senses target power through D3, D2 and R52. The DB25 shell pads are left open.

JP6 connects the FPGA 5 V rail to the buffer supply. Remove it when supplying PL10 externally to avoid tying two sources together. The target-sense circuit stays connected to PL9.2 in both cases. Ignoring input current, V15 ≈ (Vtarget − Vf,D3 − Vf,D2) × 470 / (470 + 47). For 5 V and a hypothetical 0.4 V per diode this gives 3.82 V. Check actual thresholds and the [FPGA voltage limits](../FPGA/README.md) before use. A 2.5 V TDO high is also below the 3.15 V minimum guaranteed high input of a [74HC125](https://www.ti.com/lit/ds/symlink/sn74hc125.pdf) at 4.5 V. Review the interface for the selected devices.
