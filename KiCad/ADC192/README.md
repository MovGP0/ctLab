# ADC192 routing draft

The two [Heise copper plots](https://ftp.heise.de/ct/projekte/ctlabsvn.zip) `Layout/top_ADC192.pdf` and `Layout/bottom_ADC192.pdf` show an upper left corner cutout. Edge.Cuts removes 32.0675 × 15.875 mm with a 0.635 mm diagonal step on each axis at the inside corner. Check the milling radius and clearance to the host before ordering.

The front carries U4, U5 and the clock and data fanout. The AGnd and DGnd pours split near U4 with JP1 retained in the schematic. The replacement footprints change the local paths. Check the return paths around U4, the clock waveforms and the analogue noise floor before relying on converter performance.
