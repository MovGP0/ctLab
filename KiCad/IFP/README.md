# IFP interface assembly

The routed Eurocard keeps the DE9, XPort and USB-B on the same panel edge. The nominal PL4 opening sits about 0.8 mm inside the edge. The XPort projects by 2.54 mm. Its local silkscreen stops before the cut and its fabrication layer retains the full outline. Check the actual plug reach through the panel, mounting hardware, isolation distances and enclosure clearances before assembly.

RS1 uses the [EDAC 626 nine-way socket drawing](https://files.edac.net/edac/content/series/og/English/EDAC%20625%20626%20Series%20D-sub%20Connectors%20English%20Ordering%20Guide.pdf#page=3). The manufacturer's nominal distance from the rear contact row to the board edge is 14.84 + 2.84 = 17.68 mm. The mounting holes are 8 mm from that edge. The earlier generic footprint put the mounting centres 9.20 mm from the rear row instead of 9.68 mm. The custom footprint uses the manufacturer's spacing, with the shield pads left open. Check chassis bonding and connector clearance before assembly.

JP1–JP3 select which interface drives the bus. R1 is reserved for testing. Review the [XPort guide](https://cdn.lantronix.com/wp-content/uploads/pdf/900-310M_XPort_IG_10042022.pdf#page=12) before implementing the shield and thermal connections. Mains protection, isolation and creepage require independent review.

## Routing review

The rotated `Layout/board_IFP.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) guides the transformer and interface arrangement. The primary wiring is on B.Cu between the transformer rows. U4 power and the interface return pass along the lower edge. The USB circuitry uses both faces. Check USB signal quality and the chassis return, including the connector shields, before release.
