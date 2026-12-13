* DA12-8, alternating full-scale steps with one transition per 1 ms.
Vdac step 0 PULSE(0 20.475 1u 10n 10n 1m 2m)
R11 step mux 220
Ron mux hold 180
Chold hold 0 100n
.TRAN 0.5u 2m 0 0.5u
.END
