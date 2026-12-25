* Independent load cases for conductor current, not simultaneous drive settings.
* GPIO transition at 1 MHz into 100 pF through assumed source impedance.
Vio drive 0 PULSE(0 3.3 100n 10n 10n 490n 1u)
Rdriver drive load 100
Cline load 0 100p
Vaux aux 0 3.3
Ri2c aux 0 1800
Raux aux 0 1000
Rpull aux 0 10000
Rrx aux 0 2200
* Nominal on-state voltage after LED and sink drops
Vbus loop 0 3.3
Rloop loop 0 220
* Magnitude comparisons for input filter branches at 230 V RMS, 50 Hz.
Vbleed line 0 230
Rbleed line 0 1.5meg
* 330 nF X2 capacitor reactance at 50 Hz.
Rcap line 0 9645.754
Vinput dc 0 0.7
Rprimary dc 0 1
.tran 0.5n 2u 0 0.5n
.end
