# SSR8 routing draft

**Mains review required before fabrication or use.** KiCad checks ordinary board rules here. Mains insulation, creepage, clearance, protective measures and thermal limits have no approval.

The [article](../../ctLab/schalter-satt-291054.md) and `Layout/board_Out8-Netz.pdf` from the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) show the eight switching lanes. B.Cu carries all tracks and the control-side ground pour. Each terminal pair runs separately to pins 1 and 2 of its relay on 1.25 mm tracks without vias. The terminal spacing changes the bends. The PL9 control fanout follows the same pattern as OUT8.
