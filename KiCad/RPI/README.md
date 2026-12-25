# RPI · Raspberry Pi 3B, 3B+, 4B and 5 rack carrier

**Engineering prototype. Hold fabrication and mains connection for an independent safety review.** PL3, the input filter and the primary side of PS1 carry hazardous voltage. An encapsulated converter does not establish safety of the assembled rack.

[KiCad project](RPI.kicad_pro) · [Schematic](RPI.kicad_sch) · [Routed PCB](RPI.kicad_pcb) · [BOM](BOM.csv) · [Feather panel](../EFP/README.md) · [Waveshare panel](../EFP-C6/README.md)

![Carrier viewed from the component side, with the Pi exposed through the cutout](assembly.png)

See the [SolidCraft 3U assembly and fabrication notes](../../Mechanical/RPI/README.md) and [priced sourcing BOM](../../Mechanical/RPI/BOM.csv) for the [10 HP host module](../../Mechanical/RPI/RPI-Module.sc), mounting blocks and optional subrack.

For a single PCB accepting either RECOM or Mean Well, open the [RPIF project](../RPIF/README.md).

## Choose the host

One routed carrier accepts all four assemblies. Select the KiCad variant before exporting the BOM. Only U1 changes on the board. The checked-in BOM and the KiCad 3D view show the Pi 5. Use the [SolidCraft assemblies](../../Mechanical/RPI/README.md) to check the other port arrangements and [U1 options](../../Mechanical/RPI/U1-options.csv) for pricing. Fit **one** matching printed insert in the common unmarked metal plate.

| Board drawing | KiCad variant | Insert | PL1 |
| --- | --- | --- | --- |
| [Pi 3B](../../datasheets/RPi3B-mechanical.pdf) | `Pi3B` | [Pi 3](../../Mechanical/RPI/Insert-Pi3.stl) | Leave unplugged |
| [Pi 3B+](../../datasheets/RPi3Bplus-mechanical.pdf) | `Pi3Bplus` | [Pi 3](../../Mechanical/RPI/Insert-Pi3.stl) | Leave unplugged |
| [Pi 4B](../../datasheets/RPi4B-mechanical.pdf) | `Pi4B` | [Pi 4](../../Mechanical/RPI/Insert-Pi4.stl) | Optional EFP |
| [Pi 5](../../datasheets/RPi5-mechanical.pdf) | Default | [Pi 5](../../Mechanical/RPI/Insert-Pi5.stl) | Optional EFP |

The Pi 3B and 3B+ provide the host UART but lack the second hardware UART on GPIO4/5. Omit the ESP32 panel and link for both. PL1 still carries fused 5 V. Pi 3A+, Compute Modules and keyboard models are outside this design.

Fit at most one optional control panel. [EFP](../EFP/README.md) uses the ESP32-S3 Feather and [EFP-C6](../EFP-C6/README.md) uses a Waveshare display with a flat surround. Both use the same PL1 pinout and Pi UART settings. The [C6 supply report](../EFP-C6/power/supply.csv) uses the same cable and load as the Feather report below.

## Rack fit

RPI takes the IFP host role. Allow 10 HP for RPI and another 10 HP if fitting EFP. Keep [PS3-2](../PS3-2/PS3-2.kicad_pro) for the other cards. RPI supplies its own Pi, the host interface and the optional panel. Do not parallel the two supplies. The existing example harness still illustrates the historical IFP.

The carrier follows the IFP 160 × 100 mm Eurocard outline and four Ø2.5 mm mounting holes. The rear is at the left of the top view. The open cutout at the right exposes the processor and clears the Pi's stacked USB and Ethernet jacks. Use those jacks directly through the rack front. The optional EFP mounts independently to the right of RPI.

U1 represents the purchased Pi and its underside socket. Fit the 2 × 20 female socket on **B.Cu**. The Pi faces the carrier with its J8 pins pointing into the socket. The [socket drawing](../../datasheets/Samtec-SSW.pdf) and selected board drawing above govern the fit. Use insulating mounting hardware. The STEP assembly assumes an 11 mm board gap. Check actual stack height, thread engagement and socket mating length before choosing spacers.

| Feature | Coordinates in mm from upper left, viewed from F.Cu |
| --- | --- |
| Pi PCB | x 75–160, y 13–69 |
| Four Ø2.7 holes | x 78.5 and 136.5, y 16.5 and 65.5 |
| J8 pin 1, pin 2 | (83.37, 17.77), (83.37, 15.23) |
| J8 pin 39, pin 40 | (131.63, 17.77), (131.63, 15.23) |

The opening extends back to X = 139.75 mm at both ends of the port row to clear the Ethernet shell in either orientation. The nominal rear shell limit is X = 140.5 mm on the older boards. Check the 0.75 mm margin and nearby spacers before ordering.

The models show approximate component envelopes. Check the actual rail and faceplate, jack overhang, microSD access, cable bends, fan, cooler and neighboring cards with the chosen Pi. Allow for the module above the carrier and the Pi below. A standard full-width active cooler has not been fit-checked.

## Host and cables

Use one host on the loop. Replace the IFP.PL2 cable with RPI.PL2. Use straight 10-way IDC to the first card input, for example ADAIO.PL3. Retain the last card's return jumpers. The host does not export a shared digital ground on this connector.

| PL2 | Circuit |
| --- | --- |
| 1, 2 | TX sink through R4 and open-drain U2 |
| 3, 4 | Host 5 V for the first receiver LED |
| 5, 6 | Individually open |
| 7, 8 | Return LED cathode at U3 pin 3 |
| 9, 10 | Return LED anode through R5 |

The [SN74LVC1G07](../../datasheets/SN74LVC1G07.pdf) operates from Pi 3.3 V. R3 holds TX high when the GPIO floats. The two 220 Ω resistors follow IFP. With a 5 V source, 1.4 V LED and 0.3 V sink, estimated current is (5 − 1.4 − 0.3) / 220 ≈ 15 mA and resistor dissipation is 50 mW. Verify both loop currents and logic margins on the actual chain. U3 is a [6N137](../../datasheets/6N137.pdf) with enable high and its output pulled up to 3.3 V. Do not apply 5 V to Pi signal pins.

| Pi interface | Physical J8 pins | GPIO | Role |
| --- | --- | --- | --- |
| Opto-Bus | 8 TX, 10 RX | 14, 15 | All models, 38400 baud, 8N1 |
| PL1 | 7 TX, 29 RX | 4, 5 | Optional [EFP cable](../EFP/README.md) with 1 kΩ per signal, Pi 4B and 5 only |

Disable the serial login console and kernel serial output on the bus UART. Apply just the relevant settings in Raspberry Pi OS `/boot/firmware/config.txt`, then reboot. See the [UART configuration guide](https://www.raspberrypi.com/documentation/computers/configuration.html#configure-uarts) and [firmware overlay list](https://github.com/raspberrypi/firmware/blob/master/boot/overlays/README).

| Board | Opto-Bus setting | Add only when fitting EFP |
| --- | --- | --- |
| Pi 3B and 3B+ | `enable_uart=1` | Unavailable |
| Pi 4B | `enable_uart=1` | `dtoverlay=uart3` |
| Pi 5 | `dtoverlay=uart0-pi5` | `dtoverlay=uart2-pi5` |

With the stock Bluetooth mapping on Pi 3 and 4, enabling the primary mini UART fixes its clock. On Pi 5 the default primary serial device serves the debug header. Check the GPIO mux and device names on the installed system before opening the port. Leave hardware flow control disabled so GPIO6/7 stay available on PL4. Keep other overlays off these signals.

Once the hardware is qualified, check the loop with an identification request such as `0:IDN?` followed by CRLF. See the [ctLab bus article](../../ctLab/0711%20modulbaukasten-291034.md). Host software and panel firmware are separate work.

## PL4 expansion ribbon

**PL4 carries 22 direct 3.3 V GPIO signals and 12 DGnd returns.** Power the add-on board separately. PL4 shares the Pi ground, so connecting it directly to an isolated ctLab card would bridge that isolation. Use an isolator on the add-on if its ground must remain separate. Keep 5 V and external power off every PL4 pin. Prevent either board from driving an unpowered peer, including through pull-ups. Disconnect power before plugging or unplugging the ribbon.

Use the keyed [Würth 61203421621](../../datasheets/61203421621.pdf) and a straight 34-conductor ribbon with [61203423021 sockets](https://www.we-online.com/components/products/datasheet/61203423021.pdf). Use the same pin numbering on the receiving board. Viewed from F.Cu with the Pi ports to the right, the key faces J8. The triangle marks pin 1 at the lower left. Align the stripe with pin 1 at both ends and confirm continuity. This connector has a custom pinout. Use the [PL4 mapping CSV](PL4.csv) when designing the mating PCB.

| PL4 odd | Signal | J8 pin | PL4 even | Signal | J8 pin |
| ---: | --- | ---: | ---: | --- | ---: |
| 1 | GPIO2 · I2C1 SDA | 3 | 2 | DGnd | — |
| 3 | GPIO3 · I2C1 SCL | 5 | 4 | DGnd | — |
| 5 | GPIO17 | 11 | 6 | GPIO18 | 12 |
| 7 | DGnd | — | 8 | GPIO27 | 13 |
| 9 | GPIO22 | 15 | 10 | DGnd | — |
| 11 | GPIO23 | 16 | 12 | GPIO24 | 18 |
| 13 | DGnd | — | 14 | GPIO10 · SPI0 MOSI | 19 |
| 15 | GPIO9 · SPI0 MISO | 21 | 16 | DGnd | — |
| 17 | GPIO25 | 22 | 18 | GPIO11 · SPI0 SCLK | 23 |
| 19 | DGnd | — | 20 | GPIO8 · SPI0 CE0 | 24 |
| 21 | GPIO7 · SPI0 CE1 | 26 | 22 | DGnd | — |
| 23 | GPIO6 | 31 | 24 | DGnd | — |
| 25 | GPIO12 · PWM | 32 | 26 | GPIO13 · PWM | 33 |
| 27 | DGnd | — | 28 | GPIO19 | 35 |
| 29 | GPIO16 | 36 | 30 | DGnd | — |
| 31 | GPIO26 | 37 | 32 | GPIO20 | 38 |
| 33 | DGnd | — | 34 | GPIO21 | 40 |

The [Pi pin table](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio) lists the available functions. Enable the desired peripheral before use. GPIO2 and GPIO3 already have 1.8 kΩ pull-ups to 3.3 V on the Pi. GPIO0/1 stay reserved for HAT identification. GPIO4/5 and GPIO14/15 remain dedicated to EFP and the Opto-Bus even when the panel is absent.

The 22 traces run directly from J8 to PL4 with no signal vias or buffers. They are 0.20 mm wide and 5.86–11.99 mm long. The [routed copper report](../trace-widths/routed.csv) shows no new width warnings. Its 100 mA comparison tests copper resistance only. Never use that value as a GPIO drive rating. Keep the ribbon short, on the low-voltage side and clear of the card guide. Check cable dressing, power sequencing, bus timing and signal integrity with the actual add-on before use.

## Module revisions

See the [comparison of isolated modules with integrated filters](Supply-options.md) before committing to a PCB batch. The current board and BOM use the original Hi-Link circuit.

The design uses the solder-in [Hi-Link HLK-30M05](https://www.hlktech.com/en/Goods-332.html), 5 V, 6 A, 30 W. The [manufacturer V1.6 PDF](../../datasheets/HLK-30M05.pdf) describes the GaN series on printed page 1. The filter follows pages 6–7. The footprint uses the page 9 drawing, translated from bottom view and checked against the top view.

**Confirm the exact module with the supplier before ordering.** The [older distributor V1.0 PDF](../../datasheets/HLK-30M05-legacy.pdf) gives inconsistent case dimensions and calls the positive pin 4 in its table. V1.6 calls it 6. The PCB uses **3 negative, 6 positive**. With pin 1 as origin, top view, the other holes are 2 at (0, 5.08), 3 at (51, −17.78) and 6 at (51, −10.16) mm. The assumed case is 57.5 × 33.5 × 23.8 mm. Check a physical sample against the drill pattern and polarity. Manufacturer tolerances exceed the spare drill clearance. Do not substitute by model string alone.

## Power and safety review

- PL3 pin 1 is line and pin 2 is neutral. The design assumes a protected 230 V rack with a defined mains inlet, external disconnect, strain relief and appropriate chassis bonding. There is no protective-earth terminal on this PCB. Require review of touch protection, conductor retention, chassis and fastener spacing, insulation class, transient environment, thermal derating, fault paths, fuse breaking capacity, MOV failure protection and EMC. Verify approvals for the specific converter and end product.
- FS1 is a slow 2 A fuse followed by a 5 Ω cold NTC. RV1, the 330 nF X2 capacitor and two series 750 kΩ discharge resistors are across the filtered input before the choke. Nominal RC time constant is 0.495 s. At 230 V each resistor dissipates about 18 mW. Never rely on this time constant to establish a safe touch voltage.
- L1 uses the [horizontal 27 mH, 0.8 A TDK part](../../datasheets/B82722A.pdf). The KiCad stock pad numbers differ from the manufacturer's right-hand pair. Footprint pads 1–2 and 3–4 each span 20 mm. Confirm both windings, phasing, line rating and current at temperature.
- The [project rule](RPI.kicad_dru) checks an 8 mm primary-to-secondary copper target. Primary net spacing is set to 1.6 mm. These are design assumptions. DRC does not qualify insulation, creepage along parts, access through holes or the module's internal isolation.
- Feed J8 pins 2 and 4 together. **Never connect another Pi power source, including micro-USB, USB-C or PoE.** Direct GPIO power bypasses USB-C negotiation. Retain default peripheral limits and leave `PSU_MAX_CURRENT` unset. See the [Pi 5 power note](../../datasheets/RPi5-power.pdf). A 6 A nameplate does not establish 5 A at the Pi.
- Budget 2.5 A for the Pi 3B or 3B+ with no EFP. For the Pi 4B and Pi 5, the initial allowance is 3 A for the Pi including USB, 0.75 A for EFP and 0.10 A for host logic and the loop. At 5 V that is 19.25 W with the panel. See the [supply recommendations](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#power-supply). FS2 protects the panel branch. The module specifies 5 ± 0.2 V at full load before connector losses. Check inrush, short-circuit behavior, USB load steps, ripple, voltage at J8, undervoltage logging and sustained temperatures before deciding on a higher limit.

The [RSpice and ground-plane checks](power/README.md) use 35 µm copper, 10 °C rise and 50 mV per conductor. At 3 A the parallel Pi feed drops up to 8.51 mV in copper. At the full 3.85 A supply allowance the widened panel feed drops 37.35 mV on RPI, down from 55.74 mV. EFP adds 38.43 mV of positive copper drop. Including estimated returns, cable, fuse, contacts and D1, check for about 4.38 V at the Feather pads from a nominal 5 V source. Verify the complete path under load before release. The primary check uses the module's 0.7 A operating limit as a DC comparison only.
