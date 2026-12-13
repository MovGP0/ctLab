* DA12-8: a selected channel makes a full-code change (voltages relative to old value).
* U1A is a settled source. U3 is a fixed resistance. No output cable load here.
Vstep target 0 PULSE(0 20.475 1u 1n 1n 2m 4m)
* Ideal drive, U3 at 180 ohms
R11a target da 100
Rona da a 180
Ca a 0 100n
R11b target db 220
Ronb db b 180
Cb b 0 100n
* Same drive, U3 at 480 ohms
R11c target dc 100
Ronc dc c 480
Cc c 0 100n
R11d target dd 220
Rond dd d 480
Cd d 0 100n
* Illustrative 10 mA available to charge the capacitor, at 480 ohms
B100 0 e I=min(0.010,max(-0.010,(V(target)-V(e))/580))
Rle  e 0 1T
Ce e 0 100n
B220 0 f I=min(0.010,max(-0.010,(V(target)-V(f))/700))
Rlf  f 0 1T
Cf f 0 100n
.TRAN 100n 1m
.MEAS TRAN ideal100 TRIG V(target) VAL=10.2375 RISE=1 TARG V(a) VAL=20.4725 RISE=1
.MEAS TRAN ideal220 TRIG V(target) VAL=10.2375 RISE=1 TARG V(b) VAL=20.4725 RISE=1
.MEAS TRAN high100 TRIG V(target) VAL=10.2375 RISE=1 TARG V(c) VAL=20.4725 RISE=1
.MEAS TRAN high220 TRIG V(target) VAL=10.2375 RISE=1 TARG V(d) VAL=20.4725 RISE=1
.MEAS TRAN limited100 TRIG V(target) VAL=10.2375 RISE=1 TARG V(e) VAL=20.4725 RISE=1
.MEAS TRAN limited220 TRIG V(target) VAL=10.2375 RISE=1 TARG V(f) VAL=20.4725 RISE=1
.END
