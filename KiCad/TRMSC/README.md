# TRMSC compensation and assembly

The parts list in c’t 15/2007 assigns C21 both 22 pF and an omission. The drawing and `Schematics/schem_DDS-TRMSC.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) show 22 pF between pins 5 and 8 of U9. Both leave C20 and C22 without values. The [schematic](TRMSC.kicad_sch) fits C21 and leaves C20 and C22 DNP.

At midband R24 + R25 = 940 kΩ. Ignoring source impedance and switch resistance, the inverting signal gain is −Rf / 940 kΩ and the noise gain is 1 + Rf / 940 kΩ.

| Selected feedback | Signal gain | Noise gain |
| --- | ---: | ---: |
| R30, 470 kΩ | −0.5 | 1.5 |
| R31, 4.7 kΩ | −0.005 | 1.005 |

Both noise gains are below three. The [NE5534 data sheet](https://www.ti.com/lit/ds/symlink/ne5534.pdf) specifies internal compensation for gains of three or more and characterizes unity gain with 22 pF. This supports retaining C21. Check high-frequency response and phase margin with the actual switch and board capacitance. C20 and C22 are in the input network and cannot substitute for C21.

Use the default assembly with DDS. For either DIV board select the `DIV` BOM variant, fit JP2 and omit PL3–PL5. PL2.2 carries the input and PL2.1 the return.

## Board outline and routing

The upper left corner is removed from the PCB on Edge.Cuts, following both `Layout/board_*_DDS-RMS.pdf` plots in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). The nominal cut is 32.0675 × 15.875 mm on the 5 mil grid. Check the inside tool radius and clearance above the host for both assemblies. The title moves below the cut.

Both layers carry AGnd copper with a separately routed DGnd return. Verify the input guard area, stray capacitance and frequency response with the actual assembly.
