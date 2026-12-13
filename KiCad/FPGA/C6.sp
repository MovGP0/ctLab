* FPGA VccInt charge balance, starting at 1.20 V.
* 1 Mohm establishes the DC operating point, negligible recharge during pulse.
* 100 mA deficit for 1 us equivalent area including both 2 ns ramps.
Vpre pre 0 1.2
Rpre1 pre bulk 1Meg
Rpre2 pre small 1Meg
C6bulk bulk 0 22u
C6small small 0 100n
* C9, C11 and C14 in parallel on each rail
Cbypass1 bulk 0 300n
Cbypass2 small 0 300n
Iload1 bulk 0 PULSE(0 100m 100n 2n 2n 998n 5u)
Iload2 small 0 PULSE(0 100m 100n 2n 2n 998n 5u)
.TRAN 0.5n 1.2u 0 0.5n
.END
