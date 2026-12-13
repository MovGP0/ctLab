# DIV with LM399

The empty [DIV.R13 trimmer position](../DIV/README.md) is intentional. The LM399 changes the reference circuit. R13 is an optional offset adjustment for U6 in the shared acquisition circuit.

The [partially routed layout](DIV-LM399.kicad_pcb) places U5 and U8 with the reference adjustment and filtering components. The common circuitry uses the same positions and input routing as [DIV](../DIV/DIV.kicad_pcb). Review the [shunt width warnings, panel wiring and fitting notes](../DIV/README.md) before completing the layout.
