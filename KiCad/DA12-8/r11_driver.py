"""Run the DA12-8 acquisition test with TI's local SLOJ067.ZIP and RSpice."""
import argparse
import csv
import subprocess
import tempfile
import zipfile
from pathlib import Path


def simulate(cli, work, r11, ron, rising):
    # U1B has already settled. U1A sees the nominal offset and trimmed gain.
    # Switches release the old voltage before connecting the new one at 5.005 us.
    deck = f"""* DA12-8 U1A and a single selected channel
.include tl072.lib
Vp vp 0 15
Vn vn 0 -15
Vref ref 0 2.048
Voffset bias 0 1.024
Vbuf buf 0 {0 if rising else 2.0475}
X1 bias fb vp vn out TL072
R1 out fb 10k
R2 ref fb 10k
R46 buf fb 1k
R11 out d {r11}
Vold old 0 {-10.235 if rising else 10.24}
Vgate gate 0 PULSE(0 5 5u 10n 10n 2m 4m)
Son d cap gate 0 enabled
Soff old cap 0 gate precharge
.model enabled SW(Ron={ron} Roff=1e12 Vt=2.5 Vh=0)
.model precharge SW(Ron=1 Roff=1e12 Vt=-2 Vh=0)
Ch cap 0 100n
.tran 100n 1.2m 0 200n
.end
"""
    (work / "driver.sp").write_text(deck, encoding="ascii")
    subprocess.run([cli, "run", "driver.sp", "-o", "driver.csv", "--format", "csv"],
                   cwd=work, check=True, stdout=subprocess.DEVNULL)
    with (work / "driver.csv").open(newline="", encoding="utf-8-sig") as file:
        data = [(float(row["time"]), float(row["V(CAP)"]), float(row["I(R11)"]))
                for row in csv.DictReader(file) if row["time"][:1].isdigit()]
    target = data[-1][1]
    if data[-1][0] < 1.19e-3 or abs(target - (10.24 if rising else -10.235)) > 0.01:
        raise ValueError(f"Unexpected final sample {data[-1]}")
    # Last entrance into the half-LSB band about the model's own final voltage.
    last = max(i for i, (_, v, _) in enumerate(data) if abs(v - target) > 0.0025)
    elapsed = data[last + 1][0] - 5.005e-6
    peak = max(abs(current) for _, _, current in data)
    return elapsed * 1e6, peak * 1e3


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="TI SLOJ067.ZIP")
    parser.add_argument("--cli", default="rspice", help="RSpice command or absolute path")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder, zipfile.ZipFile(args.archive) as source:
        work = Path(folder)
        model = source.read("TL072.301").replace(b"\r", b"").rstrip(b"\x1a")
        (work / "tl072.lib").write_bytes(model)
        print("R11  Ron  step  settling/us  peak/mA")
        for ron in (180, 480):
            for r11 in (100, 220):
                for rising in (True, False):
                    elapsed, peak = simulate(args.cli, work, r11, ron, rising)
                    print(f"{r11}  {ron}  {'up' if rising else 'down':4}  {elapsed:11.2f}  {peak:7.2f}")


if __name__ == "__main__":
    main()
