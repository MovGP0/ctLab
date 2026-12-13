# PM8 panel fit

The routed 43.18 × 100 mm board keeps the four mounting holes, LCD, LED centers, Up and Down buttons and encoder on the panel axes in the [PM8 artwork](https://ftp.heise.de/ct/projekte/ctlabsvn.zip). U1, PL1 and the contrast trimmer R4 are on the back. The larger trimmer sits below the display and button area.

The artwork superimposes SW3 and SW4 at Enter. The separate footprints here have incompatible drills. SW4 stays at Enter and SW3 has a separate position 31.24 mm below the encoder target. For the original panel, check the encoder push contact and omit SW3 if unused. Fitting both requires a separate opening. Check the control centers and rear clearances with a panel print before drilling.

SW4 uses a vertical [ALPS EC11E push encoder](https://tech.alpsalpine.com/cms.media/product_catalog_ec_01_ec11e_en_611f078659.pdf) as a representative alternative to the Panasonic example. Check the chosen shaft height, bushing, switch travel and mounting holes against the front panel. The MP pads are mechanical. Confirm the phase order at PL1 with the selected part. Swapping A and B reverses the reported rotation.

The routing follows `board_top_PM8.pdf` and `board_bottom_PM8.pdf`. U1 runs parallel to the long edge on the back so the LCD data pads face their header. The front ground pour extends below the original artwork to reach the separate SW3 and R4.
