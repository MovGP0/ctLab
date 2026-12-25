"""RSpice DC network from routed power traces plus signal and return-path checks."""
import argparse
import csv
import math
import re
import subprocess
import tempfile
from pathlib import Path

from budget import Board, COPPER_MM, DROP_V, HERE, KICAD, Load, RHO, SUPPLIES, measure, run, thermal_mm, write
from return_plane import plane
from routed import geometry, path_metrics, point

WIRE_OHM = RHO * 289.08 / .205
# name, Pi A, EFP A, receiver-side A (including any reserve), available 5 V pins
CASES = [
    ("pi3_host", 2.5, 0, .005, (2, 4)),
    ("host_only", 3, 0, .005, (2, 4)),
    ("light_panel", 3, .25, .005, (2, 4)),
    ("full_panel", 3, .75, .005, (2, 4)),
    ("allocation", 3, .75, .085, (2, 4)),
    ("pin4_only", 3, .75, .085, (4,)),
]
PI_RETURNS = (6, 9, 14, 20, 25, 30, 34, 39)


# U1 socket assignments, in order of supply, ground, RX, TX and 3.3 V.
PANEL_PINS = {
    "EFP": ("U1.19", "U1.4", "U1.14", "U1.15", "U1.2"),
    "EFP-C6": ("U1.10", "U1.11", "U1.8", "U1.9", "U1.12"),
}


class Layout:
    def __init__(self, path):
        self.board = Board(path)
        self.source = path.read_text(encoding="utf-8")
        self.graph, _ = geometry(self.source, self.board)
        for via in re.findall(r'^\t\(via\n.*?^\t\)', self.source, re.M | re.S):
            net = re.search(r'\(net "([^"]+)"\)', via)[1]
            xy = point(re.search(r'\(at ([^)]*)\)', via)[1].split())
            for a, b in [("F.Cu", "B.Cu"), ("B.Cu", "F.Cu")]:
                self.graph[net][xy, a].append(((xy, b), 0, math.inf))

    def xy(self, pin):
        (_, xy), = self.board.pads[pin]
        return point(xy)


def operating_point(exe, folder, rpi, efp, case):
    """Collapse plated pad ends, keeping parallel front and back traces distinct."""
    supply = PANEL_PINS[efp.board.name][0]
    label, pi, panel, receiver, pins = case
    lines = ["* RPI + EFP " + label + " / DC positive network referenced to ideal returns"]
    nodes, edges = {}, []

    def node(layout, net, xy, layer):
        if any(d == 0 for _, d, _ in layout.graph[net][xy, layer]):
            layer = "plated"
        return nodes.setdefault((layout.board.name, net, xy, layer), f"N{len(nodes)}")

    def terminal(layout, pin):
        (net, _), = layout.board.pads[pin]
        xy = layout.xy(pin)
        name, = {node(layout, net, pt, side) for pt, side in layout.graph[net] if pt == xy}
        return name

    def r(pin):
        return terminal(rpi, pin)

    def e(pin):
        return terminal(efp, pin)

    for layout, nets in [(rpi, ["/DVcc", rpi.board.branch("FS2.2", "PL1.1")[0]]),
                         (efp, [efp.board.branch("PL1.1", "D1.2")[0], efp.board.branch("D1.1", supply)[0]])]:
        for net in nets:
            graph = layout.graph[net]
            # Do not silently join two crossing tracks on opposite layers.
            for (xy, layer), links in graph.items():
                for (other, side), length, width in links:
                    if not length or xy >= other:
                        continue
                    assert layer == side
                    resistance = RHO * length / (width * COPPER_MM)
                    a, b = node(layout, net, xy, layer), node(layout, net, other, side)
                    edges.append((layout.board.name, net, layer, *xy, *other, length, width, resistance, a, b))
                    lines.append(f"Rt{len(edges)} {a} {b} {resistance:.14g}")

    lines.extend([f"Vs {r(rpi.positive)} 0 5", f"Ipi pi 0 {pi}",
                  f"Iled {r('PL2.3')} 0 0.015", f"Irx {r('U3.8')} 0 {receiver}",
                  f"Rfs {r('FS2.1')} {r('FS2.2')} 0.079",
                  f"Rxh1 {r('PL1.1')} lead 0.010", f"Rwire lead far {WIRE_OHM:.14g}",
                  f"Rxh2 far {e('PL1.1')} 0.010", f"Vd {e('D1.2')} {e('D1.1')} {0.4 if panel else 0}",
                  f"Ipanel {e(supply)} 0 {panel}"])
    for pin in pins:
        lines.append(f"Rj{pin} {r('U1.' + str(pin))} pi 0.010")
    lines.extend([".op", ".end", ""])
    path = folder / (label + ".sp")
    path.write_text("\n".join(lines), encoding="ascii")
    output = path.with_suffix(".csv")
    subprocess.run([exe, "run", str(path), "-q", "-o", str(output), "-f", "csv"],
                   check=True, timeout=60)
    with output.open(encoding="utf-8-sig") as file:
        data = {row["signal"]: float(row["value"]) for row in csv.DictReader(file)}

    def voltage(name):
        return data[f"V({name})"]

    def drop(first, last):
        return voltage(first) - voltage(last)

    total = -data["I(VS)"]
    assert abs(total - pi - panel - receiver - .015) < 1e-7
    segments = []
    for *detail, width, ohm, a, b in edges:
        amps = abs(drop(a, b)) / ohm
        if amps < 1e-8:
            amps = 0.
        segments.append([label, *detail, width, ohm*1000, amps, thermal_mm(amps),
                         amps*ohm*1000, amps**2*ohm*1000,
                         "thermal" if width < thermal_mm(amps) else "OK"])
    feed = drop(r(rpi.positive), r("FS2.1")) + drop(r("FS2.2"), r("PL1.1"))
    display = drop(e("PL1.1"), e("D1.2")) + drop(e("D1.1"), e(supply)) if panel else 0.
    assert abs(drop(r(rpi.positive), e(supply)) - feed - display
               - (0.4 + panel*(.079 + .02 + WIRE_OHM) if panel else 0)) < 1e-7
    contacts = [drop(r(f"U1.{p}"), "PI") / .010 if p in pins else 0. for p in (2, 4)]
    assert abs(sum(contacts) - pi) < 1e-7
    pin_drops = [drop(r(rpi.positive), r(f"U1.{p}")) for p in (2, 4)]
    pi_loss = sum(i*v for i, v in zip(contacts, pin_drops))
    feeder_loss = (panel*feed + receiver*drop(r(rpi.positive), r("U3.8"))
                   + .015*drop(r(rpi.positive), r("PL2.3")))
    assert abs(sum(row[-2] for row in segments)/1000 - pi_loss - feeder_loss - panel*display) < 1e-7
    j8_drop = max(v for i, v in zip(contacts, pin_drops) if i > 0)
    return segments, [total, *contacts, j8_drop, feed, display, voltage(e(supply)), pi_loss, feeder_loss]


def signal_cases(exe, folder, rpi, efp):
    wave = run(exe, folder, "rpi-loads")
    assert math.isclose(wave[-1]["time"], 2e-6, rel_tol=1e-6)
    currents = {n: measure(wave, "R" + n, start=1e-6)[0] for n in
                "driver i2c aux pull rx loop bleed cap primary".split()}
    assert .020 < currents["driver"].peak < .022
    assert math.isclose(currents["loop"].rms, .015, rel_tol=1e-5)
    # Independent conductor checks. Sum magnitudes for shared supply bounds.
    currents["host_logic"] = Load(.005, .005)
    currents["switches"] = Load(.00099, .00099)
    paths = []

    def add(layout, load, a, b):
        net, _ = layout.board.branch(a, b)
        length, width, ohm = path_metrics(layout.graph[net], layout.xy(a), layout.xy(b))
        rms, peak = currents[load].rms, currents[load].peak
        paths.append([layout.board.name, net, load, a, b, length, width, ohm*1000,
                      rms*1000, peak*1000, thermal_mm(rms), RHO*length*peak/(COPPER_MM*DROP_V),
                      peak*ohm*1000, rms**2*ohm*1000,
                      result(width < thermal_mm(rms), peak*ohm)])

    with (KICAD / "RPI/PL4.csv").open(encoding="utf-8") as file:
        for row in csv.DictReader(file):
            if row["GPIO"]:
                for load in ["i2c" if row["GPIO"] in ("2", "3") else "aux", "driver"]:
                    add(rpi, load, "U1." + row["J8"], "PL4." + row["PL4"])
    add(rpi, "primary", "PL3.1", "FS1.1")
    add(rpi, "primary", "FS1.2", "RT1.1")
    if rpi.board.name == "RPI":
        for a, b in [("RT1.2", "L1.1"), ("L1.2", rpi.line),
                     ("PL3.2", "L1.3"), ("L1.4", rpi.neutral)]:
            add(rpi, "primary", a, b)
        for a, b in [("L1.1", "C1.1"), ("L1.3", "C1.2")]:
            add(rpi, "cap", a, b)
        for a, b in [("C1.1", "R1.1"), ("R1.2", "R2.1"), ("C1.2", "R2.2")]:
            add(rpi, "bleed", a, b)
    else:
        add(rpi, "primary", "RT1.2", rpi.line)
        add(rpi, "primary", "PL3.2", rpi.neutral)
    for a, b in [("R4.2", "PL2.1"), ("U2.4", "R4.1"), ("PL2.7", "U3.3"),
                 ("PL2.9", "R5.1"), ("R5.2", "U3.2")]:
        add(rpi, "loop", a, b)
    for a, b in [("U1.7", "R7.1"), ("R7.2", "PL1.3"), ("PL1.4", "R8.2"), ("R8.1", "U1.29")]:
        add(rpi, "aux", a, b)
    add(rpi, "host_logic", "U1.1", "R6.2")
    add(rpi, "pull", "U1.8", "R3.2")
    add(rpi, "rx", "R6.1", "U3.6")
    for a, b in [("U1.8", "U2.2"), ("U3.6", "U1.10")]:
        add(rpi, "driver", a, b)
    _, _, rx, tx, rail = PANEL_PINS[efp.board.name]
    add(efp, "aux", "PL1.3", rx)
    add(efp, "aux", tx, "PL1.4")
    add(efp, "switches", rail, "R3.1")
    for i, pin in enumerate(("A", "B", "S1"), 1):
        add(efp, "pull", f"R{i}.2", f"SW1.{pin}")
    return paths


def result(thermal, drop):
    return " + ".join(s for s, flag in [("thermal", thermal), ("drop", drop > DROP_V)]
                      if flag) or "OK"



def analyze(exe, out, carrier, display_name="EFP", pattern=None):
    ground = PANEL_PINS[display_name][1]
    rpi, efp = Layout(carrier), Layout(KICAD / display_name / (display_name + ".kicad_pcb"))
    key = rpi.board.name, pattern
    if key not in SUPPLIES:
        raise ValueError(f"Unknown carrier/pattern {key}. Select --pattern R or M for RPIF and RPI8.")
    module, *pins = SUPPLIES[key]
    rpi.line, rpi.neutral, rpi.negative, rpi.positive = ["PS1." + pin for pin in pins]
    rpi.board.branch(rpi.negative, "U1.6")
    rpi.board.branch(rpi.positive, "U1.2")
    filtered = {"R1": "750k", "R2": "750k", "C1": "330n X2 310VAC"} if key[0] == "RPI" else {}
    for layout, expected in [(rpi, {**filtered, "R3": "10k", "R4": "220R",
                                    "R5": "220R", "R6": "2k2", "R7": "1k", "R8": "1k",
                                    "FS2": "T1A", "PS1": module}),
                             (efp, {"D1": "SS34", "R1": "10k", "R2": "10k", "R3": "10k"})]:
        for pin, value in expected.items():
            assert layout.board.values[pin] == value, (pin, value)
    out.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        paths = signal_cases(exe, folder, rpi, efp)
        trials = [operating_point(exe, folder, rpi, efp, case) for case in CASES]
    segments = [seg for rows, _ in trials for seg in rows]
    covered = {(row[0], row[1]) for row in paths} | {(s[1], s[2]) for s in segments}
    for layout in (rpi, efp):
        for net, pads in layout.board.nets.items():
            if len(pads) > 1 and net != "/DGnd":
                assert (layout.board.name, net) in covered, net

    earth = []
    summary = []
    for pitch in (.20, .125):
        r_loads = [{**{f"U1.{p}": pi / len(PI_RETURNS) for p in PI_RETURNS},
                    "PL1.2": panel, "U3.5": rx, "U2.3": .015} for _, pi, panel, rx, _ in CASES]
        e_loads = [{ground: panel} for _, _, panel, _, _ in CASES]
        returns = plane(rpi, pitch, rpi.negative, r_loads)
        display = plane(efp, pitch, "PL1.2", e_loads)
        for case, (rows, data), (rv, rp), (ev, ep) in zip(CASES, trials, returns, display):
            label, pi, panel, _, _ = case
            amps, j2, j4, jdrop, feed, screen, vbus, pi_loss, feeder_loss = data
            worst_pi = max(rv[f"U1.{p}"] for p in PI_RETURNS)
            ret = rv["PL1.2"]
            remote = ev[ground]
            earth.append([label, pitch, worst_pi*1000, ret*1000, remote*1000, rp*1000, ep*1000])
            if pitch == .20:
                continue
            one_wire = panel * WIRE_OHM
            vbus -= ret + remote + panel*(WIRE_OHM + .020)
            status = result(any(row[-1] != "OK" for row in rows),
                            max(jdrop, feed, screen, worst_pi, ret, remote, one_wire))
            summary.append([label, pi, panel, amps, amps*5, j2, j4, jdrop*1000, worst_pi*1000,
                            feed*1000, ret*1000, screen*1000, remote*1000, one_wire*1000,
                            one_wire*panel*1000, panel*79, panel*40, panel*.4,
                            vbus if panel else "", pi_loss*1000, feeder_loss*1000, screen*panel*1000,
                            sum(row[-2] for row in rows) + 1000*(rp + ep), status])
    write(out, "signals.csv",
          "board net case from_pin to_pin length_mm min_mm mOhm rms_mA peak_mA heat_mm "
          "uniform_drop_mm drop_mV loss_mW result", paths)
    write(out, "segments.csv",
          "case board net layer x1_mm y1_mm x2_mm y2_mm length_mm width_mm mOhm A heat_mm drop_mV loss_mW result",
          segments)
    write(out, "returns.csv",
          "case pitch_mm pi_max_mV carrier_panel_mV efp_mV carrier_loss_mW efp_loss_mW", earth)
    write(out, "supply.csv",
          "case pi_A panel_A source_A source_W J8_2_A J8_4_A pi_max_mV pi_return_max_mV "
          "carrier_panel_mV carrier_return_mV efp_mV efp_return_mV wire_each_mV wire_each_mW "
          "FS2_mV XH_total_mV diode_W VBUS_V pi_feed_mW shared_feed_mW efp_feed_mW pcb_supply_loss_mW result", summary)
    for row in summary:
        print(f"{row[0]}: carrier panel {row[9]:.2f} mV, {display_name} {row[11]:.2f} mV, {row[-1]}")
    print(len(paths), "signal and primary checks,", sum(p[-1] != "OK" for p in paths), "warnings")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rspice", default="rspice")
    parser.add_argument("--carrier", type=Path, default=KICAD / "RPI/RPI.kicad_pcb")
    parser.add_argument("--panel", choices=PANEL_PINS, default="EFP")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--pattern", choices=("R", "M"), help="RPIF and RPI8, R for RECOM, M for Mean Well")
    args = parser.parse_args()
    output = args.out or KICAD / ("RPI" if args.panel == "EFP" else args.panel) / "power"
    if args.carrier.stem != "RPI" and args.out is None:
        output = args.carrier.parent / "power" / (args.pattern or "") / args.panel
    analyze(args.rspice, output, args.carrier, args.panel, args.pattern)
