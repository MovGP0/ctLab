* Reduced branch fixtures. Independent loops, not simultaneous loads.
* DCG current limit model. A 0.94 V target across each selected shunt.
Vdcg drive 0 0.94
R57 drive 0 0.47
R53 drive 0 4.7
R54 drive 0 47
R55 drive 0 470
* EDL measured shunt target 0.2 V. 0.25 V separate scale check.
Vedl shunt 0 0.2
R66 shunt 0 0.1
R68 shunt 0 1
R64 shunt 0 10
R63 shunt 0 100
Vscale fs 0 0.25
R38 fs 0 0.1
* DIV PL8 stress check only, no assertion of continuous 10 A operation.
Vstress high 0 1
Rstress high 0 0.1
* ACV manual 5 V / 200 mA supply allowance. OUT8 1 A load case.
Vlogic logic 0 5
Racv logic 0 25
Rpull logic 0 4700
Rpanel logic 0 2700
* Sensitivity cases only. These resistances represent hypothetical rail loads.
Rlogic logic 0 20
Rbase logic 0 50
Rslot logic 0 10
* Pi and panel independent design allowances. Direct GPIO feed, no PD override.
Rpi logic 0 1.666666667
Refp logic 0 6.666666667
* Upper operating current from HLK-30M05 input table, excludes inrush.
Vprimary primary 0 0.7
Rprimary primary 0 1
Vaux aux 0 15
Raux aux 0 150
Rcard aux 0 300
Vcore core 0 1.2
Rcore core 0 2.4
Vout8 load 0 12
Rload load sink 10.5
Vsat sink 0 1.5
* SSR8 sinusoidal unity-power-factor 500 W load at 230 V RMS.
Vline hot 0 SIN(0 325.26911935 50)
Rssr hot 0 105.8
.TRAN 25u 20m 0 25u
.END
