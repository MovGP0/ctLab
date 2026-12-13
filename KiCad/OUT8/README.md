# OUT8 routing draft

The [article](../../ctLab/schalter-satt-291054.md) and `Layout/board_Out8.pdf` in the [Heise archive](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) show the eight repeated output stages and PL9 fanout. The terminal pitch and axial diode footprints change the bends. The output pairs run on B.Cu, with a short front link from each diode to its base resistor. DGnd stays on the control side of the optocouplers.

Check terminal polarity, inter-channel spacing, load current, transistor heating and isolation for the intended application. This is the DC card.
