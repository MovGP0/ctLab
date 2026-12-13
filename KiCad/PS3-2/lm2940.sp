* PS3-2 U3/U4 output charge deficit. No LM2940 control loop or input ripple.
* Vdrive=1 V commands a current step for 10 us. Each node starts at 5 V.
* 1 Meg resistors set the DC operating point, not the LDO output impedance.
Vpre pre 0 5
Vdrive load 0 PULSE(0 1 1u 2n 2n 10u 100u)
Rinit0 pre bare 1Meg
Cbypass0 bare 0 100n
Gstep0 bare 0 load 0 20m
.MEAS TRAN bare20 MIN V(bare) FROM=1u TO=11u

* 22 uF at -20 percent tolerance, 0.30 ohm ESR, 20 mA deficit
Rinit22_20 pre v22_20 1Meg
Cbypass22_20 v22_20 0 100n
Resr22_20 v22_20 c22_20 0.30
Cbulk22_20 c22_20 0 17.6u
Gstep22_20 v22_20 0 load 0 20m
.MEAS TRAN min22_20 MIN V(v22_20) FROM=1u TO=11u

* 22 uF at -20 percent tolerance, 0.30 ohm ESR, 100 mA deficit
Rinit22_100 pre v22_100 1Meg
Cbypass22_100 v22_100 0 100n
Resr22_100 v22_100 c22_100 0.30
Cbulk22_100 c22_100 0 17.6u
Gstep22_100 v22_100 0 load 0 100m
.MEAS TRAN min22_100 MIN V(v22_100) FROM=1u TO=11u

* 33 uF at -20 percent tolerance, 0.30 ohm ESR, 20 mA deficit
Rinit33_20 pre v33_20 1Meg
Cbypass33_20 v33_20 0 100n
Resr33_20 v33_20 c33_20 0.30
Cbulk33_20 c33_20 0 26.4u
Gstep33_20 v33_20 0 load 0 20m
.MEAS TRAN min33_20 MIN V(v33_20) FROM=1u TO=11u

* 33 uF at -20 percent tolerance, 0.30 ohm ESR, 100 mA deficit
Rinit33_100 pre v33_100 1Meg
Cbypass33_100 v33_100 0 100n
Resr33_100 v33_100 c33_100 0.30
Cbulk33_100 c33_100 0 26.4u
Gstep33_100 v33_100 0 load 0 100m
.MEAS TRAN min33_100 MIN V(v33_100) FROM=1u TO=11u

* 47 uF at -20 percent tolerance, 0.30 ohm ESR, 20 mA deficit
Rinit47_20 pre v47_20 1Meg
Cbypass47_20 v47_20 0 100n
Resr47_20 v47_20 c47_20 0.30
Cbulk47_20 c47_20 0 37.6u
Gstep47_20 v47_20 0 load 0 20m
.MEAS TRAN min47_20 MIN V(v47_20) FROM=1u TO=11u

* 47 uF at -20 percent tolerance, 0.30 ohm ESR, 100 mA deficit
Rinit47_100 pre v47_100 1Meg
Cbypass47_100 v47_100 0 100n
Resr47_100 v47_100 c47_100 0.30
Cbulk47_100 c47_100 0 37.6u
Gstep47_100 v47_100 0 load 0 100m
.MEAS TRAN min47_100 MIN V(v47_100) FROM=1u TO=11u

.TRAN 2n 12u 0 2n
.END
