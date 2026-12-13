* Full-wave secondary equivalent. Default DCP 30 V tap into C16+C17.
* The runner overrides these defaults via -D. Rsrc is effective loop resistance.
.param peak=42.42640687 load=2 rsrc=0.6 cap=4400u loss=1.6
Vsec ac 0 SIN(0 {peak} 50)
Rmeter ac 0 1G
Brect rect 0 V=max(0,abs(V(ac))-loss)
Rsource rect feed {rsrc}
Bdiode feed bus I=max(0,V(feed,bus)/0.02)
Cbank bus 0 {cap}
Rleak bus 0 1G
Bload bus 0 I=min(load,max(0,V(bus)))
.TRAN 25u 160m 0 25u
.END
