# RPIF · One carrier PCB for two isolated supplies

The narrower [RPI8](../RPI8/README.md) has the same two supply choices, a rectangular Eurocard and an 8 HP plate. This RPIF version keeps the 10 HP hardware.

[KiCad project](RPIF.kicad_pro) · [Schematic](RPIF.kicad_sch) · [Routed PCB](RPIF.kicad_pcb) · [Bare board quote files](../../Mechanical/RPI/Ordering/RPIF-quote.zip)

**Engineering prototypes only. Hold fabrication and mains operation pending independent safety review.** Fit **one** solder-in power module at PS1. Both sets of holes are electrically connected, including the unused mains holes. Treat them as live whenever powered. This is an assembly choice. Changing the fitted module requires desoldering.

The 160 × 100 mm carrier retains the original [Pi host interfaces and setup](../RPI/README.md), front cutout, mounting holes, J8 socket, Opto-Bus and optional display cable. Use the same [10 HP plate and Pi inserts](../../Mechanical/RPI/README.md). Pi 3B and 3B+ run without a display and with PL1 unplugged.

## Choose a population

| | RECOM · R pattern | Mean Well · M pattern |
| --- | --- | --- |
| Module | [RACM30-05SK/277, through-hole single output](../../datasheets/RACM30-K_277.pdf#page=10) | [IRM-30-5, PCB type](../../datasheets/IRM-30.pdf#page=4) |
| Nominal output | 5 V, 6 A | 5 V, 6 A |
| Line, neutral | R2, R1 | M1, M2 |
| Return, positive | R4, R5 | M3, M4 |
| Pi 5 BOM | [Default](BOM.csv) | [Pi5_IRM](BOM-IRM.csv) |
| Other KiCad variants | Pi3B, Pi3Bplus, Pi4B | Pi3B_IRM, Pi3Bplus_IRM, Pi4B_IRM |
| Pi 5 and flat display, one PCB pair allocated | [€333.91 net estimate](../../Mechanical/RPI/Ordering/Pi5-C6-RPIF-R.csv) | [€327.53 net estimate](../../Mechanical/RPI/Ordering/Pi5-C6-RPIF-M.csv) |
| [One build buying both five-board lots](../../Mechanical/RPI/Ordering/Cost-estimate.md) | €370.87 net | €364.49 net |
| SolidCraft with Pi 5 | [RECOM assembly](../../Mechanical/RPI/RPIF-R-Module.sc) | [Mean Well assembly](../../Mechanical/RPI/RPIF-M-Module.sc) |
| Preview | ![RECOM fitted](RPIF-R.png) | ![Mean Well fitted](RPIF-M.png) |

Select the matching variant for BOM export. PS1 has one combined footprint with separate numbered pads. The board and drill data are identical for both BOMs. The 3D viewer defaults to RECOM. To preview Mean Well, open PS1 footprint properties, choose 3D Models, hide the RACM model and show IRM instead. Changing the BOM variant alone leaves the default model visible. The STEP bodies and markings are simplified fit models.

![Top view with both patterns unpopulated](Patterns.png)

The R labels follow the RECOM top-view pad numbers. Position 3 is absent on the single-output module. M1 through M4 are local pad IDs assigned by function after converting the Mean Well bottom view to a top view. The IRM ST, wired and panel-mount packages do not fit. Verify hole sizes and positions with both physical samples, including manufacturer tolerances and finished drill plating.

## Circuit and measurements to verify

Both candidates incorporate input filtering. These prototypes omit the original L1, C1 and discharge resistors R1/R2. The external fuse FS1, inrush limiter RT1, varistor RV1 and separate display fuse FS2 remain. Their ratings are provisional. Verify fuse coordination, surge energy and MOV failure protection, inrush, insulation at the spare mains pads, case and mounting clearances, loaded voltage, temperature rise and rack EMC. The [primary clearance rule](RPIF.kicad_dru) retains the original 8 mm copper target. This alone cannot establish electrical safety. See the [module comparison](../RPI/Supply-options.md) and [mains review](../RPI/README.md#power-and-safety-review). Neither integrated module is confirmed as GaN.

KiCad 10 ERC, refilled DRC and schematic parity checks passed on all four prototype projects. The nominal Pi 5 assemblies were checked in SolidCraft with the 3U frame, guides, fasteners, adjacent EFP-C6 assembly and cable. No cross-component interference was reported. Internal overlaps in imported STEP components are excluded. Check physical fit, insulation, access and cable motion separately.

### RSpice and return planes

The model uses a nominal source at the selected module's pads. The second pattern stays connected as unpopulated plated holes. The allocation case draws 3 A for the Pi, 0.75 A for the display and 0.10 A for logic and the loop, totalling 3.85 A or 19.25 W. The table shows simulated millivolts of copper drop for the carrier alone. Each link opens all six cases for that display.

| Board and populated pattern | Pi feed | Worst Pi return | Panel feed | Panel return | Results |
| --- | ---: | ---: | ---: | ---: | --- |
| RPIF R | 10.89 | 16.18 | 35.79 | 4.82 | [C6](power/R/EFP-C6/supply.csv) · [Feather](power/R/EFP/supply.csv) |
| RPIF M | 8.50 | 6.11 | 33.41 | 9.34 | [C6](power/M/EFP-C6/supply.csv) · [Feather](power/M/EFP/supply.csv) |
| [RPIR](../RPIR/README.md) | 10.89 | 16.27 | 36.22 | 4.82 | [C6](../RPIR/power/EFP-C6/supply.csv) · [Feather](../RPIR/power/EFP/supply.csv) |
| [RPIM](../RPIM/README.md) | 8.50 | 5.82 | 33.41 | 5.45 | [C6](../RPIM/power/EFP-C6/supply.csv) · [Feather](../RPIM/power/EFP/supply.csv) |
| [RPIC](../RPIC/README.md) | 8.51 | 5.56 | 37.35 | 11.64 | [C6](../RPIC/power/EFP-C6/supply.csv) · [Feather](../RPIC/power/EFP/supply.csv) |

All modeled paths passed the 35 µm, 10 °C and 50 mV per conductor screen. The cable, contacts, FS2 and panel diode also consume voltage. At nominal input the full loop estimates about 4.42 V at the C6 or 4.39 V at the Feather on RPIF. Check the actual module minimum and load transients. The 0.7 A primary case is a comparative copper check. It excludes rectifier pulses, startup and faults. See the [model assumptions](../RPI/power/README.md).

From the repository root, repeat for each pattern and panel. Omit the pattern argument for RPIR, RPIM and RPIC.

```powershell
foreach ($pattern in 'R','M') {
    foreach ($panel in 'EFP','EFP-C6') {
        py KiCad/trace-widths/rpi_power.py --rspice D:/GitHub/RSpice/target/debug/rspice.exe --carrier KiCad/RPIF/RPIF.kicad_pcb --pattern $pattern --panel $panel
    }
}
py -m unittest discover -s KiCad/trace-widths
```
