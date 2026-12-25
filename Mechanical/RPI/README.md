# RPI8 · 3U Opto-Bus host and optional ESP32 controls

[RPI8 KiCad project](../../KiCad/RPI8/README.md) · [Five-host shopping lists](Ordering/README.md) · [Hardware fit notes](Stock-fit/README.md)

The rectangular carrier uses a single 8 HP panel. The Pi and either solder-in AC/DC module share the component side. Both the Mean Well [host](RPI8/RPI8-M-Module.sc) and the RECOM [host](RPI8/RPI8-R-Module.sc) use the same SCHROFF brackets. The [Mean Well rack](RPI8/Rack-M-C6.sc) and [RECOM rack](RPI8/Rack-R-C6.sc) show an optional independent 10 HP control module. For a standalone host omit the entire control module and cable. Leave PL1 unplugged.

![Three inserts for Pi 3, 4 and 5](RPI8/Front.png)

## Dimensions and installation

| Part | Drawing or fit check |
| --- | --- |
| [Aluminium front plate](RPI8/RPI8-Panel.dxf) | 40.34 × 128.40 × 2.50 mm. The panel rear face is Z = 0. |
| Two [SCHROFF 60807-181 brackets](Stock-fit/README.md) | Ø2.8 plate holes at X 23.625, Y 14.70 and 113.70 mm. Two M2.5 × 6 front screws. |
| PCB holes H7/H8 | Ø2.8 at 5.70 mm from the front and 5.55 from either end. Two M2.5 × 8 screws with Ø6 washers. Guide centre X = 29.565. |
| Host insert | Choose [Pi 3B or 3B+](RPI8/Insert-Pi3.stl), [Pi 4B](RPI8/Insert-Pi4.stl) or [Pi 5](RPI8/Insert-Pi5.stl). Use two M2.5 × 8 screws and low-profile nuts. |
| Pi support | Four insulating sleeves, 19 mm nominal, M2.5 × 25 nylon screws and nuts. Measure the seated socket stack before ordering. |
| Rails | Four 5.9 × 3.3 slots and M2.5 fastening points per plate. Check the actual rack hardware. |

**Hold fabrication until the bracket offsets and ports are measured.** The [trial strip](Stock-fit/SCHROFF-60807-181-trial.step) reproduces the front 20 mm of the new card. Keep power disconnected pending the [independent safety review](../../KiCad/RPI8/README.md#power-and-safety-review). The printed trim has no safety function.

[Side view](RPI8/Stack.png) · [Installed rack with optional panel](RPI8/Installed.png) · [Pi substitutions](U1-options.csv)

## Choose the display

The [ESP32-S3 Feather](../../KiCad/EFP/README.md) on the left has a raised cover above the flush TFT. The [ESP32-C6 Waveshare](../../KiCad/EFP-C6/README.md) on the right places the connectors behind the screen. Choose the C6 for a flat surround and a larger display. Each replaces the other in the same 10 HP bay. Both use the same [plate](EFP-Panel.dxf), [marking](EFP-Marking-only.dxf), encoder location and link cable. The PCB, printed parts and spacers are specific to the chosen display.

![Feather on the left and flat Waveshare on the right](Displays.png)

Use the [Feather insert](Insert-EFP.stl) with the [short knob](Knob.step) or the [C6 insert](Insert-EFP-C6.stl) with the [long knob](Knob-C6.step). Use four M3 × 8 front and M3 × 6 rear screws. The separate display is optional on Pi 4 and 5.

### Flush TFT

The [Adafruit 5483 PCB](https://github.com/adafruit/Adafruit-ESP32-S3-TFT-Feather-PCB) places the 17.6 × 31 mm TFT at (25.25, 79.218) in panel coordinates. The printed frame allows 0.6 mm per side. Its face and the display target Z = 2.5 mm. A hood above the visible area projects 5.1 mm beyond the plate to clear the USB-C, battery and STEMMA connectors and buttons. Leave those connectors unplugged. For USB service, isolate power, disconnect PL1 and remove the display PCB from the panel.

Measure the distance **H** from the front of the assembled EFP carrier PCB to the display surface with the headers fully seated. Use four equal spacer stacks of length **H − finished plate thickness**. The design assumes 11 mm between PCBs, 1.6 mm Feather PCB, a 0.30 mm bond layer and a 1.60 mm [representative TFT](https://cdn-learn.adafruit.com/assets/assets/000/082/881/original/C13930-001_1.14__ZJY114IPS_datasheet.pdf#page=4). That gives 14.50 − 2.50 = **12.00 mm**. The bond and module thicknesses are estimates. Measure a sample and shim or shorten all four posts equally. Aim for flush to 0.1 mm recessed on a straightedge. Keep soldered header tails below the frame, which has 0.9 mm nominal space above the Feather PCB. Check buttons, flex tail, header joints and glass for contact, and retest encoder travel after any spacer change.

### Waveshare flat panel

The [module drawing](../../datasheets/ESP32-C6-LCD-1.47-mechanical.pdf) gives a depth of 5.10 mm from the LCD face to the rear of the controller PCB and 7.60 mm to the M2 boss seats. Install USB down. The common metal plate accepts a flat PA12 insert with a 20.60 × 38.25 mm front opening and 21.80 × 39.60 mm rear relief. The extra clearance at the bottom accommodates the display flex.

1. Measure the mated PCB gap **G**. The design assumes 11.00 mm from the EFP-C6 PCB to the rear of U1 with both sockets fully engaged. Fit four insulating sleeves of length **G − 2.50 mm** between U1's threaded bosses and the carrier. Nominal sleeves are Ø3.2 outside, Ø2.2 inside and 8.50 mm long. Install M2 × 12 screws from behind the PCB. The estimated engagement is 1.90 mm. Confirm usable thread depth, sleeve clearance beside the headers and safe seating before tightening.
2. Set the four M3 panel posts to **G + 5.10 mm − plate thickness**, nominally 13.60 mm. Check the glass against a straightedge and adjust all four posts equally. Keep the 12 mm Feather posts separate.
3. Use the [C6 knob](Knob-C6.step). Its hub reaches 1.6 mm farther back to preserve the same shaft engagement and push clearance. The nominal cable length remains 289.08 mm. Allow the service loop to extend 0.8 mm farther back. The rear USB connector, buttons and card slot are for service with the panel removed.

## Rebuild and checks

Run from the repository root with SolidCraft CLI and KiCad 10 on PATH. The first step generates the shared bracket STEP. The second builds the two separate display assemblies. The third uses the C6 assembly as the neighbouring module in the rack checks.

~~~powershell
py Mechanical/RPI/bracket.py
py Mechanical/RPI/build.py
py Mechanical/RPI/compact.py
py Mechanical/RPI/stock_fit.py
py Mechanical/RPI/Ordering/prepare.py
~~~

Both host supply options, Pi 3 and 4 envelopes with the larger supply, and both C6 rack assemblies were checked for interference between components. The model omits internal checks within each imported component, production tolerances and external harnesses. Check retained screw length, insulating clearances, ventilation, plugs and cable movement with samples.
