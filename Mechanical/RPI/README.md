# ctLab · 3U Raspberry Pi 3B, 3B+, 4B and 5 host and optional ESP32 controls

For the **8 HP host** use the separate [compact build](../../KiCad/RPI8/README.md), [8 HP plate](RPI8/RPI8-Panel.dxf) and [matching inserts](RPI8/). The 10 HP display is unchanged.

The [Raspberry Pi host](../../KiCad/RPI/README.md) occupies 10 HP. Its USB and Ethernet ports face forward. The optional [ESP32 display and encoder](../../KiCad/EFP/README.md) occupy another 10 HP to its right. Each module has a separate plate, four rail screws and its own board mountings. Only the detachable four-wire cable joins them.

Open [Rack.sc](Rack.sc) in SolidCraft to see both units installed in the 19-inch, 3U, 84 HP reference subrack. This leaves 64 HP for other cards, or 74 HP with the host alone. For a host-only build, omit the EFP module and cable and cover unused bays.

![Both modules installed in the reference subrack](Installed.png)

**Prototype for mechanical review.** Confirm the guide location, rail thread and sample components against the actual rack before releasing the metalwork. The rack is an interface model with simplified profiles and fasteners. It is not a manufacturing drawing for the purchased chassis. The adjacent bays and rear are open to show placement. Do not energize this configuration. Refer to the [mains review](../../KiCad/RPI/README.md#power-and-safety-review). The completed equipment needs suitable protection against access, including through the connector window, blank bays, vents and rear, plus an independent chassis bonding, cable retention, insulation and cooling review.

## Alternative Pi 5 carrier assemblies

The [RPIF dual-pattern PCB](../../KiCad/RPIF/README.md) has two population previews. Open [RPIF with RECOM](RPIF-R-Module.sc) or [RPIF with Mean Well](RPIF-M-Module.sc) in SolidCraft. The dedicated boards have separate [RPIR](RPIR-Module.sc), [RPIM](RPIM-Module.sc) and [RPIC](RPIC-Module.sc) snapshots. All reuse the Pi 5 plate, insert, blocks and screws. These files embed the alternative populated PCB and are separate from the original build script outputs.

## Choose the display

The [ESP32-S3 Feather](../../KiCad/EFP/README.md) on the left has a raised cover above the flush TFT. The [ESP32-C6 Waveshare](../../KiCad/EFP-C6/README.md) on the right places the connectors behind the screen. Choose the C6 for a flat surround and a larger display. Each replaces the other in the same 10 HP bay. Both use the same [plate](EFP-Panel.dxf), [marking](EFP-Marking-only.dxf), encoder location and link cable. The PCB, printed parts and spacers are specific to the chosen display.

![Feather on the left and flat Waveshare on the right](Displays.png)

## Choose one insert per module

From left to right, the preview shows Pi 3B/3B+, Pi 4B, Pi 5 and the ESP32 display. The first three use the same carrier PCB and laser-cut plate. Only the installed Pi and printed insert change. The Pi 3 hosts the Opto-Bus alone. Leave PL1 unplugged and omit the EFP module and cable. The Pi 4B and Pi 5 can use the separate panel. See the [host setup](../../KiCad/RPI/README.md#host-and-cables).

![Fronts of the three host options and the flush ESP32 display](Variants.png)

| Host or control | Print one at 1:1 in mm | Editable insert | Insert STEP | Installed module |
| --- | --- | --- | --- | --- |
| Pi 3B or 3B+ | [Insert-Pi3.stl](Insert-Pi3.stl) | [SolidCraft](Insert-Pi3.sc) | [STEP](Insert-Pi3.step) | [SolidCraft](RPI-Pi3-Module.sc) · [STEP](RPI-Pi3-Module.step) |
| Pi 4B | [Insert-Pi4.stl](Insert-Pi4.stl) | [SolidCraft](Insert-Pi4.sc) | [STEP](Insert-Pi4.step) | [SolidCraft](RPI-Pi4-Module.sc) · [STEP](RPI-Pi4-Module.step) |
| Pi 5 | [Insert-Pi5.stl](Insert-Pi5.stl) | [SolidCraft](Insert-Pi5.sc) | [STEP](Insert-Pi5.step) | [SolidCraft](RPI-Module.sc) · [STEP](RPI-Module.step) |
| Feather | [Insert-EFP.stl](Insert-EFP.stl) | [SolidCraft](Insert-EFP.sc) | [STEP](Insert-EFP.step) | [SolidCraft](EFP-Module.sc) · [STEP](EFP-Module.step) |
| Waveshare | [Insert-EFP-C6.stl](Insert-EFP-C6.stl) | [SolidCraft](Insert-EFP-C6.sc) | [STEP](Insert-EFP-C6.step) | [SolidCraft](EFP-C6-Module.sc) · [STEP](EFP-C6-Module.step) |

Use black PA12 SLS for the first samples. The STLs have the rear ears down. For filament printing, plan support under the overhangs and confirm hole size, temperature resistance and warping on a test print. The printed pieces are trim. They have no assigned electrical protection or insulation function.

Fit each insert from behind the metal **before** fitting the PCB. The two tabs seat on the back of the plate. Secure them with two M2.5 × 8 pan heads from the front and two thin M2.5 nuts behind the tabs. Check the 2.8 mm holes, 0.25 mm perimeter clearance and fastener engagement after finishing. Do not bend the plate or clamp the glass. To change a host, isolate the rack, remove the module, separate the board from its plate, change U1 and swap the insert. No alteration to the metal is needed.

## Files for the shop

See the [shopping list and supplier comparison](Ordering/README.md) for a Pi 5 with the flat Waveshare panel, the [laser cutting inquiry](Ordering/Panels-quote.zip) and separate bare PCB quote files for all three projects.

| Module | Laser cut | Mark only, **do not cut** | Other parts |
| --- | --- | --- | --- |
| RPI | [RPI-Panel.dxf](RPI-Panel.dxf) | Leave blank | Machine and tap two [aluminium blocks](Block.step) |
| EFP | [EFP-Panel.dxf](EFP-Panel.dxf) | [PUSH / SET](EFP-Marking-only.dxf) | Print one [knob](Knob.step) in black PA12 or machine it from polymer, then finish the bore to fit |

Cut one plate per module from 2.5 mm EN AW-5754 aluminium and deburr both faces. Use millimetres at 1:1, viewed from the front. The EFP cut and marking files share the lower-left origin of that plate. Keep their original coordinates when importing. Independently centering the lettering will misregister it. Mark EFP only. The cut contours represent finished edges. The shop applies its own kerf compensation. Confirm minimum feature size and tolerances with the selected shop. Keep any specified bonding surfaces free of insulating finish.

| Assembly | SolidCraft | STEP |
| --- | --- | --- |
| Raspberry Pi host | [Module](RPI-Module.sc) · [Plate](RPI-Panel.sc) · [Block](Block.sc) | [Module](RPI-Module.step) · [Plate](RPI-Panel.step) · [Block](Block.step) |
| ESP32 controls | [Module](EFP-Module.sc) · [Plate](EFP-Panel.sc) · [Knob](Knob.sc) | [Module](EFP-Module.step) · [Plate](EFP-Panel.step) · [Knob](Knob.step) |
| Both modules with cable and rack | [Rack.sc](Rack.sc) | [Rack.step](Rack.step) |
| Waveshare alternative with cable and rack | [Rack-C6.sc](Rack-C6.sc) · [Knob](Knob-C6.sc) | [Rack-C6.step](Rack-C6.step) · [Knob](Knob-C6.step) |

Only the EFP module includes a thin marking layer. The panel STEP files contain only metal. Use the previews below if the SolidCraft editor displays the orange cable route over the solids.

![Front panel and controls](Front.png)

## Dimensions and installation

The [Fischer Elektronik catalogue, pages N31 and N50](https://www.fischerelektronik.de/fileadmin/fischertemplates/download/Katalog/cases.pdf#page=148) gives the EGTO 384 240 rack envelope and [TFP 3 10 panel dimensions](https://www.fischerelektronik.de/fileadmin/fischertemplates/download/Katalog/cases.pdf#page=167). The port and mounting details are specific to these boards. The rack model spans 482.6 × 132.5 mm and extends 235.5 mm behind the faceplate seat. The knob reaches 17 mm in front of that seat. The rail screws assume M2.5 threaded inserts. Verify this against the supplied strips.

Both plates are 50.5 × 128.4 mm. The installed pitch is 50.8 mm, leaving a nominal 0.30 mm gap. The following coordinates are local to **each plate**. In the rack model the RPI origin is X = 0 and the EFP origin is X = 50.8 mm.

| Plate | Feature | Size in mm | Centres from lower left in mm |
| --- | --- | --- | --- |
| Each | Four horizontal rail slots | 5.9 × 3.3, R1.64 ends | X 7.45 and 43.05, Y 3 and 125.4 |
| RPI | Carrier block screws | 2 × Ø3.4 | X 22, Y 19.712 and 108.612 |
| RPI | Insert opening | 23.8 × 60, R1.5 | (33.4, 73.2) |
| RPI | Insert screws | 2 × Ø2.8 | X 36.4, Y 39.2 and 107.2 |
| EFP | Spacer screws | 4 × Ø3.4 | X 7.47 and 43.03, Y 17.68 and 109.12 |
| EFP | Insert opening | 29.7 × 57.5, R1.5 | (25.25, 86) |
| EFP | Insert screws | 2 × Ø2.8 | X 5.5 and 45, Y 82 |
| EFP | Knob opening | Ø12.5 | (25.25, 36.7) |

### Host openings

The Pi lower edge is at Y = 45.2 mm. The three openings in each insert follow the port centres below. USB cutouts are 17.7 × 16.4 mm, Ethernet cutouts 15.4 × 17.4 mm. The Pi 3 insert face is recessed 0.9 mm from the aluminium for the shorter jack overhang. The Pi 4 and 5 inserts are recessed 0.1 mm.

| Drawing | Lower, Y in mm | Middle | Upper |
| --- | --- | --- | --- |
| [3B](../../datasheets/RPi3B-mechanical.pdf) and [3B+](../../datasheets/RPi3Bplus-mechanical.pdf) | Ethernet 55.45 | USB 74.2 | USB 92.2 |
| [4B](../../datasheets/RPi4B-mechanical.pdf) | USB 54.2 | USB 72.2 | Ethernet 90.95 |
| [5](../../datasheets/RPi5-mechanical.pdf) | Ethernet 55.4 | USB 74.3 | USB 92.2 |

### Flush TFT

The [Adafruit 5483 PCB](https://github.com/adafruit/Adafruit-ESP32-S3-TFT-Feather-PCB) places the 17.6 × 31 mm TFT at (25.25, 79.218) in panel coordinates. The printed frame allows 0.6 mm per side. Its face and the display target Z = 2.5 mm. A hood above the visible area projects 5.1 mm beyond the plate to clear the USB-C, battery and STEMMA connectors and buttons. Leave those connectors unplugged. For USB service, isolate power, disconnect PL1 and remove the display PCB from the panel.

Measure the distance **H** from the front of the assembled EFP carrier PCB to the display surface with the headers fully seated. Use four equal spacer stacks of length **H − finished plate thickness**. The design assumes 11 mm between PCBs, 1.6 mm Feather PCB, a 0.30 mm bond layer and a 1.60 mm [representative TFT](https://cdn-learn.adafruit.com/assets/assets/000/082/881/original/C13930-001_1.14__ZJY114IPS_datasheet.pdf#page=4). That gives 14.50 − 2.50 = **12.00 mm**. The bond and module thicknesses are estimates. Measure a sample and shim or shorten all four posts equally. Aim for flush to 0.1 mm recessed on a straightedge. Keep soldered header tails below the frame, which has 0.9 mm nominal space above the Feather PCB. Check buttons, flex tail, header joints and glass for contact, and retest encoder travel after any spacer change.

### Waveshare flat panel

The [module drawing](../../datasheets/ESP32-C6-LCD-1.47-mechanical.pdf) gives a depth of 5.10 mm from the LCD face to the rear of the controller PCB and 7.60 mm to the M2 boss seats. Install USB down. The common metal plate accepts a flat PA12 insert with a 20.60 × 38.25 mm front opening and 21.80 × 39.60 mm rear relief. The extra clearance at the bottom accommodates the display flex.

1. Measure the mated PCB gap **G**. The design assumes 11.00 mm from the EFP-C6 PCB to the rear of U1 with both sockets fully engaged. Fit four insulating sleeves of length **G − 2.50 mm** between U1's threaded bosses and the carrier. Nominal sleeves are Ø3.2 outside, Ø2.2 inside and 8.50 mm long. Install M2 × 12 screws from behind the PCB. The estimated engagement is 1.90 mm. Confirm usable thread depth, sleeve clearance beside the headers and safe seating before tightening.
2. Set the four M3 panel posts to **G + 5.10 mm − plate thickness**, nominally 13.60 mm. Check the glass against a straightedge and adjust all four posts equally. Keep the 12 mm Feather posts separate.
3. Use the [C6 knob](Knob-C6.step). Its hub reaches 1.6 mm farther back to preserve the same shaft engagement and push clearance. The nominal cable length remains 289.08 mm. Allow the service loop to extend 0.8 mm farther back. The rear USB connector, buttons and card slot are for service with the panel removed.

### Installation

1. Check the selected Pi drawing, actual connector shells, USB plugs, Ethernet latch and [TFT module](../../datasheets/Adafruit-5483.pdf) against a full-size paper print. The STEP modules are simplified. The display opening accounts for the active area in the [Adafruit board layout](https://github.com/adafruit/Adafruit-ESP32-S3-TFT-Feather-PCB).
2. Machine both 10 × 8 × 10 mm blocks identically. In Block.step the panel seat is Z = 0 and the right side is X = 10. Tap **M3 × 0.5** from the front at X = 3.19, Y = 4, with at least 6 mm usable thread. Tap **M2 × 0.4** from the right at Y = 4, Z = −4.063 with at least 3.6 mm usable thread. Modelled depths are 7 and 4.2 mm. The STEP bores show nominal thread envelopes. Use tap drills and check blind drill depth before machining. Keep the two bores separate.
3. Use the two front mounting holes of RPI with M2 × 5 side screws and M3 × 8 front screws. The rear rides in the guides. The carrier front edge sits 0.4 mm behind the panel and its guide centre is X = 29.565. The harness must be installed before sliding the unit into the guides. The Pi uses four 11 mm insulating sleeves, M2.5 × 18 bolts and nuts. Check the socket stack and residual thread engagement with the actual board.
4. Fit four female spacers (12 mm for Feather, 13.6 mm for Waveshare) with M3 × 8 front and M3 × 6 rear screws. Do not use the old 18 mm spacers or the historical PM8 spacer height. The display and encoder are fixed by the EFP hole pattern.
5. The 20 mm EC11E shaft ends about 5.50 mm beyond the outer face for Feather and 3.90 mm for Waveshare. The knob has a Ø10 mm nose, 1.25 mm radial clearance, 1.5 mm face clearance and a nominal Ø6.15 × 7.3 mm blind socket. Check the [0.5 mm push option](../../datasheets/ALPS-EC11E.pdf) with the actual panel before bonding the hub to the shaft. With full travel there is 1 mm clearance at the skirt and about 1.2 mm at the encoder bush. Keep adhesive out of the bearing. This knob uses a bonded cylindrical socket on the flat shaft.
6. If fitting EFP, route the straight-through XH cable through the carrier window, away from the mains end. The Ø4 mm bundle follows a 289 mm centreline between plug exits. The loop behind EFP provides slack to pull it forward for unplugging. Allow extra wire for contacts and dressing. Check wire bend limits, strain relief, cooler clearance and service access before crimping. The assembly models plugs and a bundled loom. Internal contacts, the existing rack mains feed, protective bonding, Opto-Bus ribbon and other ctLab cards are outside the model.
7. Secure each plate independently with four M2.5 × 8 screws. For service, isolate the rack from power first. Support the board and disconnect the panel cable before fully withdrawing either module. Disconnect the supply and Opto-Bus ribbon before withdrawing RPI. Do not hot-plug the modules.

![Two independently mounted modules with the connecting loom](Stack.png)

The RPI module includes the [PL4 expansion header](../../KiCad/RPI/README.md#pl4-expansion-ribbon) near the upper guide. The header centre is 8.10 mm from the board edge. With 3.00 mm of guide overlap and the 9.00 mm nominal housing width, the guide gap is only 0.60 mm before tolerances. The STEP model uses the generic KiCad IDC34 envelope. The expansion ribbon, mating sockets and receiving PCB depend on the add-on and are excluded from this assembly and its cost. Confirm plug access and cable bends against the physical guide and rack before release.

## Purchasing estimate

For the flat panel, replace **all EFP rows** with [BOM-EFP-C6.csv](BOM-EFP-C6.csv). Retain Link once. The replacement module is estimated at €97.20 net, using US$12.99 for the [header version](https://www.waveshare.com/product/esp32-c6-lcd-1.47.htm) at €0.90 per US dollar. Confirm header population before buying. With the Pi 5 host and cable that is €360.41 in an existing rack or €581.81 with the reference subrack.

Filter the [68-line sourcing BOM](BOM.csv) by **Assembly** and sum **Line EUR net**. For the host alone in an existing rack, select RPI. Use [U1-options.csv](U1-options.csv) to substitute the Pi and insert. Estimated host costs are €184.04 for Pi 3B, €188.24 for Pi 3B+, €241.18 for Pi 4B and €259.67 for Pi 5. Each includes one €12 printed insert allowance and €0.74 for its fixings. Adding the controls requires both EFP and Link. Kit contents have zero additional cost. The electronics rows retain all 34 KiCad references, with sockets and headers listed separately. Alternative capacitor choices are marked for electrical, footprint and derating checks. Verify the [Hi-Link revision](../../KiCad/RPI/README.md#module-revisions) with the supplier before buying.

| Assembly | Includes | EUR before VAT |
| --- | --- | ---: |
| RPI | Carrier, 4 GB Pi 5, plate, two blocks and hardware | 259.67 |
| EFP | Display PCB, TFT Feather, encoder, plate, knob and hardware | 100.27 |
| Link | Removable four-wire cable and connectors | 3.54 |
| **Both modules in an existing rack** | | **363.48** |
| 3U rack | Optional subrack, guides, inserts and cabinet fixings | 221.40 |
| **Both modules and reference subrack** | | **584.88** |

Each plate carries half of a joint batch estimate (€17.50 for cutting and €10.00 for finishing, with marking on EFP only). Request separate pricing when ordering a single plate.

Prices are single-build estimates. “Listing” uses a supplier price or conversion, including [BerryBase's 4 GB Pi](https://www.berrybase.de/raspberry-pi-5-4gb-ram) at €127.90 gross divided by 1.19 and [Adafruit 5483](https://www.adafruit.com/product/5483) at US$24.95 using a planning rate of €0.90 per US dollar. “Allowance” indicates an estimated unit cost. “RFQ” indicates a budget placeholder requiring a quote. Supplier links identify sourcing options. Stock, pack minimums and compatibility remain to be confirmed. VAT, freight, tools, adhesive, assembly labour, certification, boot media and existing rack infrastructure are excluded. PCB costs allocate one board from a batch.

## Rebuild and checks

From the repository root with Python 3.12, SolidCraft CLI 0.62 and KiCad 10 installed, run `python Mechanical/RPI/build.py`. This replaces the generated mechanical designs, exports and previews. Keep manual design changes separately before regenerating. KiCad exports the two populated boards from origin (50, 50) mm. SolidCraft embeds them, builds the custom parts, then creates each standalone module and embeds both STEP assemblies in the rack. The independent BOM is maintained separately.

The build checks all four KiCad host BOM selections, both display BOMs, the two cut DXFs and the EFP marking DXF. It checks eleven round bores, a test change of the encoder opening to Ø13 mm, the rack envelope, the panel gap and module widths. The Feather rack has 62 screws. The C6 rack has 66. RPI has 10 closed cut contours. EFP has 13 cut contours and 9 marking contours. Each printed insert is a single closed solid. The STL checks cover edge pairing, winding and hole count.

For an independent fit check, extract the STEP file from the [Waveshare mechanical archive](https://docs.waveshare.com/ESP32-C6-LCD-1.47/Resources-And-Documents) and set `WAVESHARE_STEP` to its path before rebuilding. This checks the vendor geometry against the plate, printed insert, socket envelopes and four sleeves. The tracked KiCad model is a simplified envelope made from the drawing.

The default rack uses the Pi 5. Pi 3 and 4 assemblies replace the KiCad Pi 5 reference model with simplified PCB, connector, header and mounting envelopes. The build checks these hosts independently, then checks the Pi 4 with the EFP and cable. The TFT surface is checked against the outer plane of the aluminium.

SolidCraft checks for cross-component interference. Internal overlaps within imported components are excluded. The tests cover the nominal static assembly. They do not establish physical tolerances, contact pressure, plug insertion, cable motion, electrical safety or EMC compliance.
