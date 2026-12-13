# DDS output options

The drawing in c’t 15/2007 and the [archived DDS schematic](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) include R10 and U13 without values. The article parts list omits them. No replacement parts or assumed values were added.

Use the default assembly for the low-impedance output or select `50R` before exporting the alternate BOM. In the ideal unloaded divider, R49 and R50 form the series leg. R51 and R52 are in parallel to AGnd. The Thevenin resistance of the divided branch is the parallel combination of both legs.

| Assembly | Direct path R45 ∥ R47 | Series | Shunt | Ideal divider gain | Divided output resistance |
| --- | ---: | ---: | ---: | ---: | ---: |
| Default | 0 Ω | 195 Ω | 5 Ω | 1/40 | 4.875 Ω |
| 50R | 50 Ω | 1950 Ω | 50 Ω | 1/40 | 48.75 Ω |

Source impedance, the protection element, relay contacts and the external load change these numbers. A 50 Ω termination across the 48.75 Ω source reduces the open-circuit level by 50 / 98.75 ≈ 0.506. Check the [relay supply margin](../PS3-2/relay-supply.md) when using PS3-2.
