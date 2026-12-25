# RPI8 stock hardware trial

**Try two SCHROFF 60807-181 zinc brackets with a laser-cut aluminium panel first.** Keep the machined blocks as the fallback. The [trial list](Hardware.csv) supplements the [existing shopping lists](../Ordering/README.md). Blank prices require a quote. None of the stock substitutions has been fitted to a physical assembly.

The [product sheet](../../../datasheets/SCHROFF-60807-181.pdf) gives the 11.1 × 10.2 × 8.6 mm envelope. The [catalogue, pp. 44–46](../../../datasheets/SCHROFF-Plug-in-Units.pdf#page=44) identifies item 5c with two M2.5 threads. The envelope alone does not locate the screw axes. Keep the current PCB, panel DXF and quote ZIP together until a sample establishes the offsets.

## Test the angle before cutting metal

| Dimension in mm | Current RPI8 | Stock trial |
| --- | --- | --- |
| Card holes H7/H8 | Ø2.5 at X 206.337 and Y 55.588 / 144.488 | Ø2.8 at X 206.43 and Y 55.55 / 144.45 for the catalogue trial |
| Card fastening pitch | 88.90, M2 | 88.90, M2.5 |
| Panel fastening centres from lower left | X 22, Y 19.712 / 108.612, Ø3.4 for M3 | Catalogue example Y 14.7 / 113.7, 99 apart. Measure X and confirm Y with the actual pair. |
| Panel back to card edge | 0.40 | Target 0.40 to preserve plug projection |
| Plate | 40.34 × 128.40 × 2.50 | Retain the 8 HP allocation and guide axis X 29.565 |

1. Use the [SolidCraft strip](SCHROFF-60807-181-trial.sc), [STEP](SCHROFF-60807-181-trial.step) or [STL](SCHROFF-60807-181-trial.stl). The strip represents the front 20 mm of a 100 × 1.6 mm card. Its X = 0 edge faces the panel. Holes are 3.57 mm back and 5.55 mm from the long dimension's ends. Confirm dimensions with calipers. Use drilled FR4 for final measurements.
2. Fit the pair to the strip and hold both panel seats against a flat reference. Measure the gap at each end. The panel seat to side screw axis distance **d = measured gap + 3.57**. To retain the RPI8 gap, place the PCB holes **a = d − 0.40** behind the front edge, or **KiCad X = 210 − a**.
3. For the standard 3.57 mm pattern to work unchanged, d must be 3.97 mm. [HEITEC p. 4](https://elektronik.heitec.de/04-elektronik/03-gehaeusetechnik/Technik-Know-How.pdf#page=4) illustrates d = 6.10 and a 2.54 gap with Ø2.7 card holes. That example could recess the ports by about 2.1 mm. Its d would require a = 5.70 and X = 204.30. **This is a sensitivity check. SCHROFF's actual d is unconfirmed.**
4. Measure the lateral offset from the face against the card to the front thread axis. In the current model that face is X 28.81. Subtract the measured offset for a bracket extending left. Check actual PCB thickness against the guide and seating face before fixing X. Verify both panel screws clear the insert, rails and slots. Check thread depths and that opposing screws cannot meet.
5. Check washer, screw and bracket footprints against copper, components and guide tracks. Test the Pi 3, 4 and 5 inserts, USB plug seating, Ethernet latch, adjacent module and rear harness with power disconnected. Update the panel, PCB, assembly, BOM and quote files as one change only after these checks. Keep the [mains review](../../../KiCad/RPI/README.md#power-and-safety-review) open.

**KiCad check.** In a scratch copy of RPI8, H7/H8 were changed to Ø2.8 NPTH at both trial positions above. KiCad 10 PCB DRC with zone refill and schematic parity reported zero violations, unconnected pads or parity issues for each option. The checks cover the hole geometry only. They cannot establish metal contact, insertion clearance or safety.

## Cost and alternatives

[RS 283-8412](https://de.rs-online.com/web/p/rack-montagezubehor/2838412) and [Bürklin 85H6577](https://www.buerklin.com/de/p/nvent-schroff/gehaeusezubehoer/60807-181/85H6577/) list the bracket. Check single-piece sales against SCHROFF's standard pack of ten. Prices below are planning estimates in euros before tax and freight.

| RPI8 host hardware only | Net EUR |
| --- | ---: |
| Two machined blocks at 22, two side screws at 0.21, two front screws at 0.22 | 44.86 |
| Two zinc brackets at 1.02, four M2.5 screws at 0.25 and two washers at 0.10 | 3.24 |
| **Potential saving per host** | **41.62** |

Keep the four M3 display front screws. If buying ten brackets at the same unit price, the first-order saving drops to €33.46. No change to machining setup, panel prices, post costs or shipping is assumed. See the [complete estimate](../Ordering/Cost-estimate.md).

[Fischer VS 3](https://www.fischerelektronik.de/fileadmin/fischertemplates/download/Katalog/cases.pdf#page=174) is a second bracket to measure. [TFP 3 8 and TFP 3 10 panel blanks](https://www.fischerelektronik.de/fileadmin/fischertemplates/download/Katalog/cases.pdf#page=167) are 40.3 and 50.5 mm wide respectively. Check the rail slots before ordering. The 8 HP blank shows two while the current host uses four. Both panels still need their own openings.

## Stock spacers

- **Pi** — Measure the fully seated [Adafruit 1992](https://www.adafruit.com/product/1992) stack first. The [glass-filled PA6 sleeve](https://spacer-express.com/plastic-spacer/250-plain-plastic-glass-filled-polyamide-spacer-2-7x5mm-for-screw-m2-5.html) offers a 19 mm selection with 2.7 bore and 5.0 OD for the four M2.5 through bolts. The model allows 5.2 OD. Check minimum pack and price at the selected length.
- **EFP-C6** — Use four [Würth 970130324 posts](../../../datasheets/WE-970130324.pdf) with equal 0.5 + 0.1 mm shims against the panel for the nominal 13.60 mm stack. Adjust to the [measured glass height](../README.md#waveshare-flat-panel). Front engagement is 8 − 2.5 − 0.6 = 4.9 mm and rear engagement is 6 − 1.6 = 4.4 mm, leaving 3.7 mm between screws in the 13 mm through thread. Check M3 screw passage through the shims. Turn a flat of each 5.5 mm hex toward the bezel. The upper post centre is 3.18 mm from the insert edge, leaving only 0.18 mm nominal to a Ø6 shim. A hex corner almost touches. Check tolerances, seating and encoder travel. Keep glass flush to 0.1 mm recessed without preload. The Feather display uses 12 mm posts instead.

## Printed plates for unpowered fit checks only

The [RPI8](Backup/RPI8-Panel-fit-only.stl) and [EFP / EFP-C6](Backup/EFP-Panel-fit-only.stl) plates reproduce the **existing** hole patterns including the custom host block holes. Print at 1:1 in mm. Keep the separate port and display inserts. Run `py Mechanical/RPI/stock_fit.py` from the repository root with SolidCraft CLI to regenerate and check the closed meshes.

At [1.27 g/cm³](https://prusament.com/wp-content/uploads/2023/07/PETG_V0_ENG.pdf#page=2) and [€49.99/kg](https://www.prusa3d.com/de/produkt/prusament-petg-v0-jet-black-1kg-nfc/?country=AT&currency=eur), solid plates use about 11.60 g and 14.41 g. With 15% waste the consumed filament costs about €0.67 and €0.83. This excludes the spool minimum, printing, labour, inserts and hardware. Retain aluminium for the intended build. Printed parts need separate stiffness, creep, retention, access, fire and bonding review. A [material rating](https://www.ul.com/insights/how-read-ul-solutions-blue-card) alone cannot qualify the assembled enclosure.

## Rack and backplane

RPI8 uses a wired Opto-Bus and separate panel, GPIO and mains connections. It has no VME or CompactPCI mating connector. [HEITEC p. 7](https://elektronik.heitec.de/04-elektronik/03-gehaeusetechnik/Technik-Know-How.pdf#page=7) shows 20.32 mm mounting pitch on both example backplanes with different connector registration. Check rear clearance even for a cable-connected card. An 8 HP host plus 10 HP display spans 18 HP. If the next module must start on a 4 HP boundary, allow 2 HP more when starting on that grid. See the [backplane reference](https://github.com/MovGP0/Obsidian_Electronics/blob/main/Bus%20Systems/Backplanes.md).
