# RPI8 · Rectangular 3U Raspberry Pi carrier

[Project](RPI8.kicad_pro) · [Schematic](RPI8.kicad_sch) · [Routed board](RPI8.kicad_pcb) · [3U assembly](../../Mechanical/RPI/RPI8/Rack-R-C6.sc)

**Prototype for review. Hold fabrication and mains operation until independently assessed.** Fit exactly one supply. Both sets of PS1 holes are wired, including the unused mains pads. Read the [power and safety review](#power-and-safety-review). The printed insert provides trim only. No quote has been requested.

![RECOM assembly in KiCad](RPI8.png)

Use two [SCHROFF 60807-181 brackets](../../Mechanical/RPI/Stock-fit/README.md) for the front plate. **Verify the bracket offsets on the trial strip before releasing PCB or panel drilling.** The STEP models use nominal screw positions pending measurement.

## Geometry and cost

The 8 HP host uses a 40.34 × 128.40 mm plate and a rectangular 160 × 100 mm card. With the optional 10 HP display the pair occupies 18 HP. The Pi and PS1 share the component side. PL4 sits below the Pi, PL1 and PL2 above. RPI8 replaces IFP as Opto-Bus host only. Keep [PS3-2](../PS3-2/PS3-2.kicad_pro) for the other cards. Do not parallel the two supplies.

The [bare PCB quote package](../../Mechanical/RPI/Ordering/RPI8-quote.zip) has four straight outline segments, no internal milling or slots, two Ø2.80 mm SCHROFF holes at the front, two Ø2.50 mm holes at the rear and four Ø2.70 mm Pi holes in the non-plated drill file. Normal perimeter separation and drilling remain. The rectangular bounding area is unchanged. Request matched quotes before assigning any reduction in bare board cost.

| Choose one PS1 | RECOM RACM30-05SK/277 | Mean Well IRM-30-5 |
| --- | --- | --- |
| Pad prefix | R | M |
| Pi 5 KiCad BOM | [Default](BOM.csv) | [Pi5_IRM](BOM-IRM.csv) |
| Pi 5 and EFP-C6, one PCB pair allocated | [€289.11](../../Mechanical/RPI/Ordering/Pi5-C6-RPI8-R.csv) | [€282.73](../../Mechanical/RPI/Ordering/Pi5-C6-RPI8-M.csv) |
| One build buying both five-board lots | €326.07 | €319.69 |
| SolidCraft host | [R module](../../Mechanical/RPI/RPI8/RPI8-R-Module.sc) | [M module](../../Mechanical/RPI/RPI8/RPI8-M-Module.sc) |
| Rack with EFP-C6 | [R assembly](../../Mechanical/RPI/RPI8/Rack-R-C6.sc) | [M assembly](../../Mechanical/RPI/RPI8/Rack-M-C6.sc) |

Estimates are net before VAT and shipping. The [cost comparison](../../Mechanical/RPI/Ordering/Cost-estimate.md) uses €8.30 per carrier and €0.94 per display PCB from five-piece orders. No outline discount is assumed. Confirm hardware, plate, insert and socket prices. For Pi3B, Pi3Bplus and Pi4B select the matching BOM variant, with the _IRM suffix for Mean Well. PS1 defaults to the R model in KiCad. To see the M package, hide the R model and show M in footprint properties. The eight BOM combinations share one PCB. The KiCad Pi model always represents Pi 5.

## Mechanical checks

![Pi 3, 4 and 5 from left to right](../../Mechanical/RPI/RPI8/Front.png)

Use the [8 HP plate DXF](../../Mechanical/RPI/RPI8/RPI8-Panel.dxf) and the compact [Pi 3](../../Mechanical/RPI/RPI8/Insert-Pi3.stl), [Pi 4](../../Mechanical/RPI/RPI8/Insert-Pi4.stl) or [Pi 5](../../Mechanical/RPI/RPI8/Insert-Pi5.stl) insert. The 8 HP insert ears clear the two zinc brackets. The [plate quote package](../../Mechanical/RPI/Ordering/Panels-RPI8-quote.zip) includes the unchanged 10 HP EFP plate and its separate marking drawing. The Pi plate stays blank.

* The [Adafruit 1992 socket](https://www.adafruit.com/product/1992) lists 16.5 mm height and 3 mm solder tails. The model assumes a further 2.5 mm for the Pi header base. That gives 3 mm nominal space above a 16 mm jack. Measure the fully seated height, insertion depth, finished drill fit and connector projection with real samples **before** cutting metal or ordering 19 mm spacers and M2.5 × 25 nylon screws. Changing the stack also moves the port openings.
* The Pi PCB ends at board Y = 137 mm. The PL4 shroud starts at 137.4 mm. Check the mating IDC housing, strain relief and ribbon bend in that 0.4 mm lateral margin. Check PL2, the Pi cooler, microSD access and airflow under sustained load. The IRM housing ends 2 mm before the Pi PCB in the nominal model.
* SolidCraft checked Pi 5 with both supplies and Pi 3/4 envelopes with the larger IRM. The modeled parts behind the plate span 3.225–32.395 mm across the two Pi 5 builds. The 8 HP plate ends at 40.34 mm. The next plate starts at 40.64 mm, leaving a 0.30 mm seam. Confirm the rack guide centre at 29.565 mm relative to the plate edge.
* With EFP-C6, both nominal 3U assemblies passed interference checks between components, including fasteners and the 289.07 mm link above the guide. Unplug the link before removing either module. Individual component internals, external bus and mains wiring, ribbon plugs, cable retention, plug insertion and production tolerances require separate review.

[Side view](../../Mechanical/RPI/RPI8/Stack.png) · [Installed](../../Mechanical/RPI/RPI8/Installed.png) · [SolidCraft generator](../../Mechanical/RPI/compact.py)

## Copper checks

[Advisory path report](../trace-widths/routed.csv) flags four paths because the 1.95 mm J8 entries are narrower than a uniform 3.1–3.5 mm estimate. Both layers carry the 5 V feed, with 4 mm trunks and short 1.95 mm entries. RSpice uses the actual lengths and parallel conductors. All six load cases for each pattern and display passed the 35 µm, 10 °C and 50 mV per conductor screen.

| 3 A Pi and 0.75 A C6 allocation | Pi feed | Pi return | Panel feed on host | C6 VBUS |
| --- | ---: | ---: | ---: | ---: |
| [RECOM](power/R/EFP-C6/supply.csv) | 19.41 mV | 14.51 mV | 26.02 mV | 4.42 V |
| [Mean Well](power/M/EFP-C6/supply.csv) | 17.62 mV | 3.71 mV | 24.23 mV | 4.43 V |

The [R Feather](power/R/EFP/supply.csv) and [M Feather](power/M/EFP/supply.csv) runs include the longer panel traces. See [model assumptions](power/README.md). Confirm the actual 5 V socket contact rating and temperature, panel voltage margin and transient loads. The single-pin case is a stress calculation. The primary 0.7 A comparison excludes inrush and faults. These results do not qualify the socket, power supply or mains assembly.

See [reproduction instructions](power/README.md) and the [mechanical build](../../Mechanical/RPI/README.md#rebuild-and-checks).

## Choose the host

One routed carrier accepts all four assemblies. Select the KiCad variant before exporting the BOM. For a fixed supply pattern only U1 changes. The checked-in BOM and the KiCad 3D view show the Pi 5. Use the [SolidCraft assemblies](../../Mechanical/RPI/README.md) to check the other port arrangements and [U1 options](../../Mechanical/RPI/U1-options.csv) for pricing. Fit **one** matching printed insert in the common unmarked metal plate.

| Board drawing | KiCad variant | Insert | PL1 |
| --- | --- | --- | --- |
| [Pi 3B](../../datasheets/RPi3B-mechanical.pdf) | `Pi3B` | [Pi 3](../../Mechanical/RPI/RPI8/Insert-Pi3.stl) | Leave unplugged |
| [Pi 3B+](../../datasheets/RPi3Bplus-mechanical.pdf) | `Pi3Bplus` | [Pi 3](../../Mechanical/RPI/RPI8/Insert-Pi3.stl) | Leave unplugged |
| [Pi 4B](../../datasheets/RPi4B-mechanical.pdf) | `Pi4B` | [Pi 4](../../Mechanical/RPI/RPI8/Insert-Pi4.stl) | Optional EFP |
| [Pi 5](../../datasheets/RPi5-mechanical.pdf) | Default | [Pi 5](../../Mechanical/RPI/RPI8/Insert-Pi5.stl) | Optional EFP |

The Pi 3B and 3B+ provide the host UART but lack the second hardware UART on GPIO4/5. Omit the ESP32 panel and link for both. PL1 still carries fused 5 V. Pi 3A+, Compute Modules and keyboard models are outside this design.

Fit at most one optional control panel. [EFP](../EFP/README.md) uses the ESP32-S3 Feather and [EFP-C6](../EFP-C6/README.md) uses a Waveshare display with a flat surround. Both use the same PL1 pinout and Pi UART settings. The [C6 supply report](power/R/EFP-C6/supply.csv) uses the same cable and load as the Feather report below.

## Host and cables

Use one host on the loop. Replace the IFP.PL2 cable with RPI8.PL2. Use straight 10-way IDC to the first card input, for example ADAIO.PL3. Retain the last card's return jumpers. The host does not export a shared digital ground on this connector.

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

Use the keyed [Würth 61203421621](../../datasheets/61203421621.pdf) and a straight 34-conductor ribbon with [61203423021 sockets](https://www.we-online.com/components/products/datasheet/61203423021.pdf). Use the same pin numbering on the receiving board. Use the pin 1 triangle on the header. Align the stripe with pin 1 at both ends and confirm continuity. This connector has a custom pinout. Use the [PL4 mapping CSV](PL4.csv) when designing the mating PCB.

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

The 22 traces run directly from J8 to PL4 with no signal vias or buffers. The [routed copper report](../trace-widths/routed.csv) shows no new width warnings. Its 100 mA comparison tests copper resistance only. Never use that value as a GPIO drive rating. Keep the ribbon short, on the low-voltage side and clear of the card guide. Check cable dressing, power sequencing, bus timing and signal integrity with the actual add-on before use.

## Power and safety review

The two 5 V, 6 A modules use different pins on PS1. Populate exactly one. [RECOM RACM30-05SK/277](../../datasheets/RACM30-K_277.pdf#page=10) uses R2 for line, R1 neutral, R4 return and R5 positive. [Mean Well IRM-30-5](../../datasheets/IRM-30.pdf#page=4) uses M1, M2, M3 and M4 respectively in the top view. Use the through-hole PCB version. Confirm the finished drill diameters and tolerances against both samples. Neither part has been confirmed as GaN.

Both modules include input filtering. FS1, RT1 and RV1 remain external and provisional. Verify fuse coordination, breaking capacity, inrush, MOV failure protection, temperatures and EMC. Include unused live pads, the rack guides, bracket screws and panel access in the insulation and bonding review.

- PL3 pin 1 is line and pin 2 is neutral. The design assumes a protected 230 V rack with a defined mains inlet, external disconnect, strain relief and appropriate chassis bonding. There is no protective-earth terminal on this PCB. Require review of touch protection, conductor retention, chassis and fastener spacing, insulation class, transient environment, thermal derating, fault paths, fuse breaking capacity, MOV failure protection and EMC. Verify approvals for the specific converter and end product.
- The [project rule](RPI8.kicad_dru) checks an 8 mm primary-to-secondary copper target. Primary net spacing is set to 1.6 mm. These are design assumptions. DRC does not qualify insulation, creepage along parts, access through holes or the module's internal isolation.
- Feed J8 pins 2 and 4 together. **Never connect another Pi power source, including micro-USB, USB-C or PoE.** Direct GPIO power bypasses USB-C negotiation. Retain default peripheral limits and leave `PSU_MAX_CURRENT` unset. See the [Pi 5 power note](../../datasheets/RPi5-power.pdf). A 6 A nameplate does not establish 5 A at the Pi.
- Budget 2.5 A for the Pi 3B or 3B+ with no EFP. For the Pi 4B and Pi 5, the initial allowance is 3 A for the Pi including USB, 0.75 A for EFP and 0.10 A for host logic and the loop. At 5 V that is 19.25 W with the panel. See the [supply recommendations](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#power-supply). FS2 protects the panel branch. Check inrush, short-circuit behavior, USB load steps, ripple, voltage at J8, undervoltage logging and sustained temperatures before deciding on a higher limit.
