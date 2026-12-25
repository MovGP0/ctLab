# EFP · ESP32-S3 display and encoder

[KiCad project](EFP.kicad_pro) · [Schematic](EFP.kicad_sch) · [Routed PCB](EFP.kicad_pcb) · [BOM](BOM.csv) · [RPI8 carrier](../RPI8/README.md)

![Separate ESP32 front panel with TFT Feather and push encoder](assembly.png)

The [3U SolidCraft assembly](../../Mechanical/RPI/README.md) shows the [separate 10 HP ESP32 module](../../Mechanical/RPI/EFP-Module.sc) mounted to the right of the Pi host. Its own aluminium plate carries the display board and encoder. A detachable four-wire cable connects the two modules. Use the [priced BOM](../../Mechanical/RPI/BOM.csv) for the board, mounting hardware, recessed knob and cable.

EFP fits a separate front-panel position beside the Raspberry Pi ports. The 43.18 × 100 mm board uses the PM8 four-hole pattern. The Ø3 mm centers are at x 3.81 and 39.37 mm and y 5.08 and 96.52 mm from the upper left. The encoder axis is at (21.59, 77.5) mm. Check the actual display window, shaft reach, USB access and spacer heights with a faceplate before machining. The STEP model is a simplified envelope.

**Fit EFP only with a Pi 4B or Pi 5.** The Pi 3B and 3B+ run the Opto-Bus host alone. See the [UART configuration](../RPI8/README.md#host-and-cables).

For the Waveshare controller with a flat surround, use the separate [EFP-C6 project](../EFP-C6/README.md). The boards share the laser-cut plate and cable. Fit only one.

## Assembly

Fit the [printed surround](../../Mechanical/RPI/Insert-EFP.stl) and the matching [short-hub knob](../../Mechanical/RPI/Knob.step). The nominal 12 mm spacers place the TFT glass flush with the 2.5 mm plate. Measure the installed glass height and follow the [adjustment procedure](../../Mechanical/RPI/README.md#flush-tft) before tightening. The hood covers the taller connectors. Program and test the Feather before installation.

Fit the [Adafruit 5483 TFT Feather](../../datasheets/Adafruit-5483.pdf) with the display forward and USB at the top. Use the **standard TFT** version. The reverse TFT and other Feather variants need their own pin and mechanical checks. Fit [female sockets](../../datasheets/Samtec-SSW.pdf) on the component side, 16 positions on the left starting at RESET and 12 on the right starting at BAT. Fit corresponding male headers to the module. The rows are 20.32 mm apart with their bottom pins aligned.

U1 pads 1–16 run down the left column. Pads 17–28 run down the right. This numbering follows the physical installation. In [Adafruit's board source](https://github.com/adafruit/Adafruit-ESP32-S3-TFT-Feather-PCB), JP1 runs in reverse and JP3 runs forward. Pads 2 and 3 both carry 3.3 V. Pin 16 is the separate TXD0 pad and stays open.

Fit PL1 on **B.Cu**. Use a short, straight, pin-for-pin four-conductor cable with [JST XH](../../datasheets/JST-XH.pdf) mating housings and terminals chosen for the wire gauge. Check pin numbers at each end. Keep the low-voltage cable away from mains wiring.

| PL1 | RPI8 | EFP |
| --- | --- | --- |
| 1 | Fused 5 V | SS34 anode, cathode to U1 pad 19 USB/VBUS |
| 2 | DGnd | U1 pad 4 ground |
| 3 | GPIO4 TX | U1 pad 14 RX |
| 4 | GPIO5 RX | U1 pad 15 TX |

Use 3.3 V UART logic. The first proposed firmware setting is 115200 baud, 8N1. The Pi handles Opto-Bus independently, so the panel can be omitted. No firmware is included. The [EC11E](../../datasheets/ALPS-EC11E.pdf) encoder uses D9 for A, D10 for B and D11 for push. Each input has a 10 kΩ pull-up to the Feather's 3.3 V supply. Decode quadrature and debounce the switch in firmware.

## Power checks

**Disconnect PL1 before plugging in USB. Leave the LiPo connector empty.** D1 blocks reverse current toward the carrier on the power lead. It does not isolate the signal pins or prevent the rack from driving VBUS at the USB port. Avoid hot-plugging or independently powering the two sides with the UART connected.

At the 0.75 A design allowance, the [copper report](../trace-widths/routed.csv) estimates 16.5 mV from PL1 to D1 and 22.0 mV from D1 to the module. The [complete path estimate](../RPI8/power/README.md) includes the RECOM carrier, fuse, contacts, cable, diode and both ground planes. It predicts 4.39 V at the module pads for a 5 V source and full design allowance. For example, 0.4 V across D1 would dissipate 0.30 W. Measure the actual diode drop, 3.3 V rail and regulator temperature with the backlight and radio active. Verify both power sequencing and restart before using the panel in the rack.
