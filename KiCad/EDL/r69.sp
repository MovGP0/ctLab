* EDL input damping. Illustrative source, one ampere drain-current step.
* Load current is imposed. No MOSFET, feedback, supply control or diode model.
Vsource src 0 12
Vstep step 0 PULSE(0 1 1u 100n 100n 60u 150u)
Ra src la 0.1
La la ina 1u
L2a ina da 4.7u
R67a ina da 1
R69a ina ca 2.2
C24a ca 0 330n
Ga da 0 step 0 1
Rb src lb 0.1
Lb lb inb 1u
L2b inb db 4.7u
R67b inb db 1
R69b inb cb 10
C24b cb 0 330n
Gb db 0 step 0 1
.MEAS TRAN dip2r2 MIN V(ina) FROM=1u TO=60u
.MEAS TRAN dip10r MIN V(inb) FROM=1u TO=60u
.MEAS TRAN overshoot2r2 MAX V(ina) FROM=61u TO=120u
.MEAS TRAN overshoot10r MAX V(inb) FROM=61u TO=120u
.TRAN 5n 120u 0 5n
.END
