# RPI8 · SCHROFF 60807-181 mounting

Use two zinc brackets per carrier. The [product sheet](../../../datasheets/SCHROFF-60807-181.pdf) gives a height of 11.1 mm, width of 10.2 mm and depth of 8.6 mm. [Catalogue pp. 44–46](../../../datasheets/SCHROFF-Plug-in-Units.pdf#page=44) specify item 5c with two M2.5 threads, Ø2.8 PCB holes spaced 88.90 mm apart and an example 99 mm panel pitch. See the [complete order](../Ordering/README.md) and [mounting alternatives](Hardware.csv).

**The screw offsets are provisional.** The [SolidCraft model](SCHROFF-60807-181.sc) is a simplified envelope using the [HEITEC p. 4](https://elektronik.heitec.de/04-elektronik/03-gehaeusetechnik/Technik-Know-How.pdf#page=4) example for depth. It assumes centred transverse bores, opposite seating faces and a 5.05 mm shift between card and panel holes at each end. Verify before releasing both drawings.

## Check the pair without power

1. Use the [trial strip STEP](SCHROFF-60807-181-trial.step) or [STL](SCHROFF-60807-181-trial.stl). It reproduces 20 × 100 × 1.6 mm of the current board. The X = 0 edge faces the plate. Use drilled FR4 for final measurements.
2. Fit the pair to the strip against a flat reference. The catalogue's 3.57 mm PCB setback would give about 2.53 mm gap if the bracket depth to the screw axis is 6.10 mm. RPI8 needs 0.40 mm to preserve jack projection. The new setback is therefore 6.10 − 0.40 = **5.70 mm**, placing H7/H8 at KiCad X = 204.30 and Y = 55.55 / 144.45. Measure the gap at each end. A different actual depth d requires KiCad X = 210 − (d − 0.40).
3. Confirm panel X = 28.725 − 5.10 = **23.625 mm** measured from the left. The card screws lie at panel Y 19.75 and 108.65, the plate screws at 14.70 and 113.70. Check M2.5 × 6 front screw engagement in the 2.5 mm plate assembly and M2.5 × 8 side screws with 0.5 mm washers. Verify seating and guide clearance on the real assembly.
4. The KiCad keepouts exclude pours, tracks and vias on both sides under the brackets and washers. Verify actual metal contact, clearance to pads and barrels, plug insertion and latch release, adjacent card and the rear harness. Check the [safety review](../../../KiCad/RPI8/README.md#power-and-safety-review) separately.

The estimated kit is €3.24 per host including two brackets at €1.02 each, four screws at €0.25 and two washers at €0.10. [RS 283-8412](https://de.rs-online.com/web/p/rack-montagezubehor/2838412) and [Bürklin 85H6577](https://www.buerklin.com/de/p/nvent-schroff/gehaeusezubehoer/60807-181/85H6577/) list the brackets. Five hosts use exactly ten brackets. Check pack minimums for the other fasteners.

## Stock spacers

- **Pi** — Measure the fully seated [Adafruit 1992](https://www.adafruit.com/product/1992) stack first. The [glass-filled PA6 sleeve](https://spacer-express.com/plastic-spacer/250-plain-plastic-glass-filled-polyamide-spacer-2-7x5mm-for-screw-m2-5.html) offers a 19 mm selection with 2.7 bore and 5.0 OD for the four M2.5 through bolts. The model allows 5.2 OD. Check minimum pack and price at the selected length.
- **EFP-C6** — Use four [Würth 970130324 posts](../../../datasheets/WE-970130324.pdf) with equal 0.5 + 0.1 mm shims against the panel for the nominal 13.60 mm stack. Adjust to the [measured glass height](../README.md#waveshare-flat-panel). Front engagement is 8 − 2.5 − 0.6 = 4.9 mm and rear engagement is 6 − 1.6 = 4.4 mm, leaving 3.7 mm between screws in the 13 mm through thread. Check M3 screw passage through the shims. Turn a flat of each 5.5 mm hex toward the bezel. The upper post centre is 3.18 mm from the insert edge, leaving only 0.18 mm nominal to a Ø6 shim. A hex corner almost touches. Check tolerances, seating and encoder travel. Keep glass flush to 0.1 mm recessed without preload. The Feather display uses 12 mm posts instead.

## Printed plates for unpowered fit checks only

The [RPI8](Backup/RPI8-Panel-fit-only.stl) and [EFP / EFP-C6](Backup/EFP-Panel-fit-only.stl) plates reproduce the current SCHROFF and display hole patterns. Print at 1:1 in mm. Keep the separate port and display inserts. Run `py Mechanical/RPI/stock_fit.py` from the repository root with SolidCraft CLI to regenerate and check the closed meshes.

At [1.27 g/cm³](https://prusament.com/wp-content/uploads/2023/07/PETG_V0_ENG.pdf#page=2) and [€49.99/kg](https://www.prusa3d.com/de/produkt/prusament-petg-v0-jet-black-1kg-nfc/?country=AT&currency=eur), solid plates use about 11.62 g and 14.41 g. With 15% waste the consumed filament costs about €0.67 and €0.83. This excludes the spool minimum, printing, labour, inserts and hardware. Retain aluminium for the intended build. Printed parts need separate stiffness, creep, retention, access, fire and bonding review. A [material rating](https://www.ul.com/insights/how-read-ul-solutions-blue-card) alone cannot qualify the assembled enclosure.

## Rack and backplane

RPI8 uses a wired Opto-Bus and separate panel, GPIO and mains connections. It has no VME or CompactPCI mating connector. [HEITEC p. 7](https://elektronik.heitec.de/04-elektronik/03-gehaeusetechnik/Technik-Know-How.pdf#page=7) shows 20.32 mm mounting pitch on both example backplanes with different connector registration. Check rear clearance even for a cable-connected card. An 8 HP host plus 10 HP display spans 18 HP. If the next module must start on a 4 HP boundary, allow 2 HP more when starting on that grid. See the [backplane reference](https://github.com/MovGP0/Obsidian_Electronics/blob/main/Bus%20Systems/Backplanes.md).
