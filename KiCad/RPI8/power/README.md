# RPI8 and display conductor checks

The [carrier summary](../README.md#copper-checks) compares the nominal 5 V source at the populated PS1 pins. Each directory includes six DC cases, branch losses, signal fixtures and returns. The other four PS1 pads remain electrically connected.

| Population | Feather | Waveshare |
| --- | --- | --- |
| RECOM | [R / EFP](R/EFP/supply.csv) | [R / EFP-C6](R/EFP-C6/supply.csv) |
| Mean Well | [M / EFP](M/EFP/supply.csv) | [M / EFP-C6](M/EFP-C6/supply.csv) |

At full allocation the Pi draws 3 A, the panel 0.75 A and the host logic and loop 0.10 A. This is 19.25 W excluding conversion losses. The Pi 3 host-only case is 12.60 W. The 50 mV drop limit applies per conductor. The complete loop includes the 289.08 mm, 0.205 mm² cable pair, [FS2](../../../datasheets/Littelfuse-372.pdf#page=2) at 79 mΩ cold, four [XH contacts](../../../datasheets/JST-XH.pdf) at 10 mΩ each and an assumed 0.4 V [D1](../../../datasheets/SS34.pdf) drop. Check actual regulator headroom, transients, warm contacts and cable length.

[Power analysis](../../trace-widths/rpi_power.py) solves separate 35 µm front and back traces and two nominal 10 mΩ J8 contacts. The single-pin case is a stress calculation. [Return analysis](../../trace-widths/return_plane.py) solves a resistor grid on filled copper, including the bracket cutbacks. The Pi current is shared equally at eight ground pins. Compare both grid pitches in each returns.csv. The model omits current crowding, pad and barrel details, converter dynamics and local heating in vias.

The [signal tests](../../trace-widths/rpi-loads.sp) include PL4 DC and switching examples, UART and Opto-Bus cases. Actual add-on loads are unknown. The primary 0.7 A DC comparison excludes rectifier pulses, inrush and faults. These results cannot qualify the [mains assembly](../README.md#power-and-safety-review).

## Reproduce

Run from the repository root after refilling the PCB zones with KiCad 10. Use Python with NumPy, SciPy and Shapely.

~~~powershell
foreach ($pattern in 'R','M') {
    foreach ($panel in 'EFP','EFP-C6') {
        py KiCad/trace-widths/rpi_power.py --rspice D:/GitHub/RSpice/target/debug/rspice.exe --pattern $pattern --panel $panel
    }
}
py -m unittest discover -s KiCad/trace-widths
~~~
