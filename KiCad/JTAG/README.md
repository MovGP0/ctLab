# Parallel-port JTAG adapter

The wiring follows `Schematics/schem_FPGA-JTAG.pdf` in the [Heise ct-Lab archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The parts list and component layout appear on p. 191 of c’t 16/2008. Use **74HC125** for both buffers. The Xilinx PC III six-pin connector numbering differs from this board's 14-way header.

| Signal | CONN5 pin | Adapter | PL9 → FPGA.PL7 |
| --- | ---: | --- | ---: |
| TMS | 4 | R56, U8C, R51 | 4 |
| TCK | 3 | R55, U8B, R57 | 6 |
| TDO return | 13 | R64, U9A, R62 | 8 |
| TDI | 2 | R53, U8A, R58 | 10 |

Pin 5 of CONN5 enables the three outgoing buffers low through R60. Pin 6 enables U8D low through R61, pulling the return node low. U9A always reads that node. U9B through U9D have grounded inputs and disabled outputs. Pin 15 senses target power through D3, D2 and R52. The DB25 shell stays isolated from the circuit. The [EDAC 621 plug](https://files.edac.net/edac/content/series/og/English/EDAC%20621%20622%20Series%20D-sub%20Connectors%20English%20Ordering%20Guide.pdf#page=2) uses a 47.04 mm mounting span and a rear row 8.08 + 2.84 = 10.92 mm from the PCB edge.

JP6 connects the FPGA 5 V rail to the buffer supply. Remove it when supplying PL10 externally to avoid tying two sources together. The target-sense circuit stays connected to PL9.2 in both cases. Ignoring input current, V15 ≈ (Vtarget − Vf,D3 − Vf,D2) × 470 / (470 + 47). For 5 V and a hypothetical 0.4 V per diode this gives 3.82 V. Check actual thresholds and the [FPGA voltage limits](../FPGA/README.md) before use. A 2.5 V TDO high is also below the 3.15 V minimum guaranteed high input of a [74HC125](https://www.ti.com/lit/ds/symlink/sn74hc125.pdf) at 4.5 V. Review the interface for the selected devices.

## Routing draft

This separate [adapter board](JTAG.kicad_pcb) follows the [article image](../../Attachements/loetfreies-basteln-291660-06.jpeg) on p. 191 and the FPGA-JTAG silk and copper plots. The outline measures 58.3 × 64 mm. CONN5 is centered at the lower edge with the rear contact row 10.914 mm from the edge on a 5 mil grid. Check mating hardware and cable orientation before fabrication.

The DB25 fan-out and PL9 signals use the component side, with crossings and buffer interconnects on the solder side. The two DGnd fills meet through plated pads. R51, R53–R56, R60 and R61 were turned end for end using the existing holes. The two SH pads share an isolated trace along the DB25 edge and remain separate from DGnd. The 0.375 mm signals and 0.625 mm supply sections follow the plot widths. The [width report](../trace-widths/routed.csv) requires a separate check of the return pours. The adapter has no added vias.
