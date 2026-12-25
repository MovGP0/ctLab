# EFP-C6 · Flat ESP32-C6 front panel

[Project](EFP-C6.kicad_pro) · [Schematic](EFP-C6.kicad_sch) · [Routed PCB](EFP-C6.kicad_pcb) · [Board BOM](BOM.csv) · [Priced module BOM](../../Mechanical/RPI/BOM-EFP-C6.csv) · [SolidCraft](../../Mechanical/RPI/EFP-C6-Module.sc)

![Waveshare controller on the front of the EFP-C6 board](assembly.png)

This is the 10 HP alternative to the [Feather EFP](../EFP/README.md). The two projects share a laser-cut plate, encoder position and four-wire link. The PCBs, printed surrounds, knobs and spacer heights differ. Fit **one** panel to [RPI8](../RPI8/README.md#host-and-cables) with a Pi 4B or 5. Leave PL1 unplugged with a Pi 3B or 3B+.

## Module and orientation

Order the [Waveshare ESP32-C6-LCD-1.47-M](https://www.waveshare.com/product/esp32-c6-lcd-1.47.htm) with headers. A bare ESP32-C6-LCD-1.47 must have compatible headers fitted before use. Verify the exact variant with the seller. The [manufacturer schematic](../../datasheets/ESP32-C6-LCD-1.47.pdf) labels the header U2. It is represented as **EFPC6.U1** on the carrier. Use the [mechanical drawing](../../datasheets/ESP32-C6-LCD-1.47-mechanical.pdf) and [rear pin map](https://docs.waveshare.com/ESP32-C6-LCD-1.47) to check the part before assembly.

Viewed from the **display side with USB down**, the right row runs from pin 1 (BOOT) at the top to 9 (TXD) at the bottom. The left row runs from 18 (GPIO5) to 10 (5 V). The rows are 17.78 mm apart on 2.54 mm pitch. Fit two [SSW-109-01-G-S sockets](../../datasheets/Samtec-SSW.pdf) on F.Cu and PL1 on B.Cu. Check continuity to ground and 5 V before inserting U1. The socket pair is unkeyed.

| PL1 | Carrier connection | Waveshare header |
| --- | --- | --- |
| 1 | Fused 5 V through D1, SS34 | 10, VCC_5V |
| 2 | DGnd | 11, GND |
| 3 | Pi GPIO4 TX | 8, RXD |
| 4 | Pi GPIO5 RX | 9, TXD |

Use the straight four-way XH cable. **Disconnect PL1 before using the USB port.** The USB input and module 5 V header share a rail. D1 alone does not isolate a connected computer and all signal paths. The metal rack and the host [mains review hold](../RPI8/README.md#power-and-safety-review) apply to this assembly.

The proposed panel protocol uses 3.3 V serial at 115200 baud, 8N1. UART0 boot output may appear on TXD. Ignore startup text until an application frame is received and keep console logging off the data channel. SW1 A, B and push go to GPIO0, GPIO1 and GPIO2 (pins 13–15). R1–R3 each pull up to pin 12 through 10 kΩ. Switches close to ground. Debounce in firmware. USB, microSD and the onboard LCD lines remain available to the controller. No firmware is included.

## Mechanical fit

Use the [flat insert, knob and mounting instructions](../../Mechanical/RPI/README.md#waveshare-flat-panel). The USB port, side buttons and card slot are service features behind the panel. Install and program the module before closing the assembly. The carrier leaves the upper 18.75 mm free of poured copper around the module antenna. Test RF performance with the aluminium plate and actual subrack.

## Conductor checks

The [RSpice load cases](../RPI8/power/R/EFP-C6/supply.csv) use the [host and cable assumptions](../RPI8/power/README.md). For the 0.75 A panel allowance, both 1.25 mm feeds together drop 9.39 mV and dissipate 7.04 mW on EFP-C6. The [plane model](../RPI8/power/R/EFP-C6/returns.csv) adds 0.39 mV. With the full host reserve, a nominal 5 V source and 0.40 V assumed across D1, the estimated module input is **4.42 V**. The design allowance is a wiring test load. Actual regulator current capability, hot diode drop, startup, backlight and radio peaks require measurement. Check voltage directly between U1 pins 10 and 11.

[Supply segments](../RPI8/power/R/EFP-C6/segments.csv) · [Signal checks](../RPI8/power/R/EFP-C6/signals.csv). Regenerate from the repository root with `py KiCad/trace-widths/rpi_power.py --panel EFP-C6 --rspice D:/GitHub/RSpice/target/debug/rspice.exe`.
