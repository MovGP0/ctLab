"""Reproduce the advisory ctLab trace inventory and branch calculations (Python 3.10+)."""
import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
import json
import math
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
KICAD = HERE.parent
COPPER_MM = 0.035
RISE_C = 10
DROP_V = 0.050
# 40 C local air plus the requested rise. Resistivity in ohm mm.
RHO = 1.724e-5 * (1 + 0.00393 * (40 + RISE_C - 20))
DETOUR = 1.25

# PS1 pad functions follow the supplier drawings. RPIF and RPI8 each have one eight-pad
# footprint, with exactly one four-pin module populated for each analysis.
SUPPLIES = {
    # Board, pattern: default value, line, neutral, return, +5 V
    ("RPI", None): ("HLK-30M05", "1", "2", "3", "6"),
    ("RPIR", None): ("RACM30-05SK/277", "2", "1", "4", "5"),
    ("RPIM", None): ("IRM-30-5", "1", "2", "3", "4"),
    ("RPIC", None): ("HLK-30M05C", "1", "2", "3", "4"),
    ("RPIF", "R"): ("RACM30-05SK/277", "R2", "R1", "R4", "R5"),
    ("RPIF", "M"): ("RACM30-05SK/277", "M1", "M2", "M3", "M4"),
    ("RPI8", "R"): ("RACM30-05SK/277", "R2", "R1", "R4", "R5"),
    ("RPI8", "M"): ("RACM30-05SK/277", "M1", "M2", "M3", "M4"),
}


# First token of the KiCad value. Revisit the fixtures if the board changes.
DCG_VALUES = dict(R53="4R7", R54="47R", R55="470R", R56="0R47", R57="0R47")
MODEL_VALUES = {
    "DCG": DCG_VALUES, "DCG-12": DCG_VALUES,
    "DCP": dict(C5="470µ", C6="470µ", C9="1000µ", C16="2200µ", C17="2200µ"),
    "PS3-2": dict(C3="470µ", C5="470µ", C9="1000µ", C10="1000µ", C15="470µ", C17="470µ"),
    "IFP": dict.fromkeys(["C9", "C10", "C11", "C12"], "470µ"),
    **{board: dict(PS1=pinout[0], U1="Raspberry", FS2="T1A")
       for (board, pattern), pinout in SUPPLIES.items()},
    "EFP": dict(U1="TFT", D1="SS34"),
    "EFP-C6": dict(U1="ESP32-C6-LCD-1.47-M", D1="SS34"),
    "EDL": dict(R63="100R", R64="10R", R66="0R1", R68="1R"),
    "DIV": dict(R38="0,1R"), "DIV-LM399": dict(R38="0,1R"),
    "DA12-8": {"R11": "220R", **{f"C{i}": "100n" for i in (6, 7, 8, 9, 12, 13, 14, 15)}},
    "PM8": dict(R10="2k7", R11="2k7"),
    "ADC192": dict(R1="2k7", R2="2k7"),
    "IO8-32": dict(R10="4k7", R11="4k7"),
}


@dataclass(frozen=True)
class Load:
    rms: float
    peak: float


def thermal_mm(amps):
    return (amps / (0.048 * RISE_C ** 0.44)) ** (1 / 0.725) * 0.0254**2 / COPPER_MM


def size(load, mm, floor):
    thermal = thermal_mm(load.rms)
    drop = load.peak * RHO * mm / (COPPER_MM * DROP_V)
    width = math.ceil(max(floor, thermal, drop) * 20) / 20
    resistance = RHO * mm / (COPPER_MM * width)
    return thermal, drop, width, load.peak * resistance * 1000, load.rms**2 * resistance * 1000


def run(exe, work, deck, **params):
    path = work / (deck + ".csv")
    cmd = [exe, "run", str(HERE / (deck + ".sp")), "-o", str(path), "-f", "csv"]
    for key, value in params.items():
        cmd.extend(["-D", f"{key}={value:.12g}"])
    sim = subprocess.run(cmd, capture_output=True, timeout=120)
    if sim.returncode:
        raise RuntimeError((cmd, sim.stderr.decode(errors="replace")[-1400:]))
    with path.open(encoding="utf-8-sig") as file:
        rows = csv.DictReader(line for line in file if not line.startswith("#"))
        return [{k: float(v) for k, v in row.items()} for row in rows]


def measure(rows, item, start=0.0):
    """Integrate the piecewise-linear current including the clipped first interval."""
    key = f"I({item.upper()})"
    integral = square = peak = 0.0
    for a, b in zip(rows, rows[1:]):
        if b["time"] <= start:
            continue
        dt = b["time"] - a["time"]
        if dt <= 0:
            raise ValueError("Non-increasing time in RSpice export")
        x, y = a[key], b[key]
        if a["time"] < start:
            x += (y - x) * ((start - a["time"]) / dt)
            dt = b["time"] - start
        peak = max(peak, abs(x), abs(y))
        integral += dt * (x + y) / 2
        square += dt * (x*x + x*y + y*y) / 3
    duration = rows[-1]["time"] - start
    return Load(math.sqrt(square / duration), peak), integral / duration


def simulate(exe, work):
    loads, bridges = {}, []
    for deck, elements, end in [
        ("loads", "R57 R53 R54 R55 R66 R68 R64 R63 R38 Rstress Racv Rpull Rpanel Rload Rssr "
         "Raux Rcard Rlogic Rbase Rslot Rcore Rpi Refp Rprimary", .020),
        ("sample", "R11", .002),
    ]:
        rows = run(exe, work, deck)
        if abs(rows[-1]["time"] - end) > 1e-8:
            raise ValueError(f"{deck} stopped early")
        for element in elements.split():
            loads[element] = measure(rows, element)[0]
    for key, expected in {"R57": 2, "R66": 2, "R38": 2.5, "Rload": 1,
                          "Rssr": 500 / 230, "Racv": .2, "Rpi": 3, "Refp": .75, "Rprimary": .7}.items():
        if not math.isclose(loads[key].rms, expected, rel_tol=1e-4):
            raise ValueError((key, loads[key]))
    if not math.isclose(loads["R11"].peak, 20.475 / 400, rel_tol=.01):
        raise ValueError(loads["R11"])

    def bridge(label, volts, amps, cap_uf, rs):
        rows = run(exe, work, "bridge", peak=math.sqrt(2)*volts, load=amps,
                   cap=cap_uf*1e-6, rsrc=rs)
        if abs(rows[-1]["time"] - .16) > 1e-8:
            raise ValueError("Bridge transient stopped early")
        rect, mean = measure(rows, "rsource", .12)
        ripple, bias = measure(rows, "cbank", .12)
        if abs(mean - amps) > .005 * amps or abs(bias) > .005 * amps:
            raise ValueError(("Not periodic or insufficient headroom", label, mean, bias))
        peak_start = max(abs(r["I(RSOURCE)"]) for r in rows if r["time"] <= .02)
        bridges.append([label, volts, amps, cap_uf, rs, mean, rect.rms, rect.peak,
                        ripple.rms, ripple.peak, peak_start])
        loads[label] = rect
        loads[label + "_cap"] = ripple

    for tap in [15, 30]:
        for resistance in [.3, .6, 1.2]:
            bridge(f"DCP_{tap}V_{resistance}R", tap, 2, 4400, resistance)
    bridge("PS3_6V", 6, .25, 1000, 1)
    bridge("IFP_9V", 9, .25, 470, 1)
    bridge("DCP_9V", 9, .25, 1000, 1)
    # Balanced split rails, two equal reservoir capacitors in series.
    bridge("split_15V", 30, .1, 235, 2)
    return loads, bridges


class Board:
    """Read KiCad 10 board pad axes directly. Flipped pad offsets are already mirrored."""
    def __init__(self, path):
        self.name = path.stem
        self.nets = defaultdict(list)
        self.pads = defaultdict(list)
        self.values = {}
        settings = json.loads(path.with_suffix(".kicad_pro").read_bytes())
        self.floor = max(.2, settings["board"]["design_settings"]["rules"]["min_track_width"])
        source = path.read_text(encoding="utf8")
        blocks = source.split('\n\t(footprint ')[1:]
        if not blocks:
            raise ValueError(f"No footprints in {path}")
        for block in blocks:
            ref = re.search(r'\(property "Reference" "([^"]+)"', block)[1]
            short = ref.split(".", 1)[1]
            self.values[short] = re.search(r'\(property "Value" "([^"]*)"', block)[1]
            x, y, *rot = map(float, re.search(r'\(at ([^)]*)\)', block)[1].split())
            angle = math.radians(rot[0] if rot else 0)
            for pad in block.split('\n\t\t(pad ')[1:]:
                pad = pad.split('\n\t\t)', 1)[0]
                net = re.search(r'\(net "([^"]+)"\)', pad)
                if net is None:
                    continue
                pin = re.match(r'"([^"]+)"', pad)[1]
                u, v, *_ = map(float, re.search(r'\(at ([^)]*)\)', pad)[1].split())
                pos = (x + u*math.cos(angle) + v*math.sin(angle),
                       y - u*math.sin(angle) + v*math.cos(angle))
                self.nets[net[1]].append((ref + ":" + pin, pos))
                self.pads[short + "." + pin].append((net[1], pos))
        declared = re.findall(r'^\t\t\t\(net "([^"]+)"\)', source, re.M)
        if not self.nets or len(declared) != sum(map(len, self.nets.values())):
            raise ValueError((self.name, "Check board format or missing pad records"))

    def branch(self, start, end):
        pins = self.pads[start] + self.pads[end]
        if not self.pads[start] or not self.pads[end] or len({p[0] for p in pins}) != 1:
            raise ValueError((self.name, start, end, pins))
        # Where two holes share a contact use the farther pair.
        direct = max(distance(p, q) for _, p in self.pads[start] for _, q in self.pads[end])
        return pins[0][0], direct


def distance(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def cases(board):
    """Yield (purpose, fixture, two pins) for a single conductor at a time."""
    name = board.name
    for ref, expected in MODEL_VALUES.get(name, {}).items():
        actual = board.values.get(ref, "")
        if actual.split()[:1] != [expected]:
            raise ValueError(f"{name}.{ref} expected {expected}, found {actual!r}. Review the RSpice model.")
    for (carrier, pattern), (_, line, neutral, ground, supply) in SUPPLIES.items():
        if name != carrier:
            continue
        suffix = f" ({pattern})" if pattern else ""
        # Each pin tested independently at the entire load to bound asymmetric sharing.
        for pin in (2, 4):
            yield "Pi feed bound" + suffix, "Rpi", "PS1." + supply, f"U1.{pin}"
        yield "Pi return" + suffix, "Rpi", "U1.6", "PS1." + ground
        for a, b in [("PS1." + supply, "FS2.1"), ("FS2.2", "PL1.1"), ("PL1.2", "PS1." + ground)]:
            yield "panel allowance" + suffix, "Refp", a, b
        primary = [("PL3.1", "FS1.1"), ("FS1.2", "RT1.1")]
        if name == "RPI":
            primary.extend([("RT1.2", "L1.1"), ("L1.2", "PS1.1"),
                            ("PL3.2", "L1.3"), ("L1.4", "PS1.2")])
        else:
            primary.extend([("RT1.2", "PS1." + line), ("PL3.2", "PS1." + neutral)])
        for a, b in primary:
            yield "primary DC sensitivity" + suffix, "Rprimary", a, b
    if name in {"EFP", "EFP-C6"}:
        supply, ground = ("U1.10", "U1.11") if name == "EFP-C6" else ("U1.19", "U1.4")
        for a, b in [("PL1.1", "D1.2"), ("D1.1", supply), (ground, "PL1.2")]:
            yield "panel allowance", "Refp", a, b
    if name in {"DCG", "DCG-12"}:
        for i, resistor in enumerate([57, 53, 54, 55], 8):
            case = f"R{resistor}"
            drain = 2 if i < 10 else 1
            yield "range", case, "PL7.4", f"Q{i}.{drain}"
            yield "range", case, f"Q{i}.3", f"R{resistor}.1"
            yield "return", case, f"R{resistor}.2", "PL6.4"
        yield "DCP emitter", "R57", "PL6.3", "R56.1"
        yield "standalone collector bound", "R57", "PL6.1", "Q12.2"
        yield "standalone emitter", "R57", "Q12.3", "R56.1"
        yield "output", "R57", "R56.2", "PL7.1"
        yield "base sensitivity", "Rbase", "Q6.1", "PL6.2"
    if name == "DCP":
        for tap, switch, pin in [(15, "SW2", 2), (30, "SW1", 1)]:
            for rs in [.3, .6, 1.2]:
                case = f"DCP_{tap}V_{rs}R"
                for start, end in [(f"PL4.{pin}", switch+".14"), (switch+".11", "FS2.1"),
                                   ("FS2.2", "RB3.2"), ("PL4.3", "RB3.3"),
                                   ("RB3.1", "C16.1"), ("RB3.4", "C16.2")]:
                    yield "charging loop", case, start, end
                for side in [1, 2]:
                    yield "bank ripple bound", case+"_cap", f"C16.{side}", f"C17.{side}"
        for a, b in [("C16.1", "Q12.2"), ("Q12.3", "PL6.3"), ("PL6.4", "C16.2"),
                     ("PL7.1", "Q12.2"), ("PL7.2", "PL6.4")]:
            yield "2 A pass path bound", "R57", a, b
        yield "base sensitivity", "Rbase", "PL6.2", "Q12.1"
    if name in {"PS3-2", "IFP", "DCP"}:
        # transformer, AC pins, bridge, first bulk positive/return, fixture
        pairs = {
            "IFP": [(1, 16, 9, 1, "C9.1", "C10.2", "split_15V"),
                    (2, 9, 10, 2, "C11.1", "C11.2", "IFP_9V"),
                    (2, 16, 15, 3, "C12.1", "C12.2", "IFP_9V")],
            "PS3-2": [(1, 16, 9, 1, "C5.1", "C3.2", "split_15V"),
                      (5, 16, 9, 4, "C17.1", "C15.2", "split_15V"),
                      (4, 16, 15, 2, "C9.1", "C9.2", "PS3_6V"),
                      (4, 9, 10, 3, "C10.1", "C10.2", "PS3_6V"),
                      (2, 10, 6, 1, "C5.1", "C3.2", "split_15V"),
                      (6, 10, 6, 4, "C17.1", "C15.2", "split_15V"),
                      (3, 10, 9, 2, "C9.1", "C9.2", "PS3_6V"),
                      (3, 6, 7, 3, "C10.1", "C10.2", "PS3_6V")],
            "DCP": [(2, 10, 6, 1, "C5.1", "C6.2", "split_15V"),
                    (1, 10, 6, 2, "C9.1", "C9.2", "DCP_9V"),
                    (1, 7, 9, 2, "C9.1", "C9.2", "DCP_9V")],
        }
        for tr, a, b, rb, pos, neg, case in pairs[name]:
            for pin, target in [(2, f"TR{tr}.{a}"), (4, f"TR{tr}.{b}"), (1, pos), (3, neg)]:
                yield f"aux TR{tr} sensitivity", case, f"RB{rb}.{pin}", target
        if name == "PS3-2":
            for u, pl, pin in [(1, 2, 9), (2, 2, 5), (3, 2, 13),
                               (4, 1, 13), (5, 1, 9), (6, 1, 5)]:
                yield "rail sensitivity", "Rlogic" if pin == 13 else "Raux", f"U{u}.3", f"PL{pl}.{pin}"
    if name == "EDL":
        yield "input", "R66", "PL11.1", "L2.1"
        for q, shunt in [(3, 66), (4, 66), (5, 68), (6, 64), (7, 63)]:
            case = f"R{shunt}"
            yield "range", case, "L2.2", f"Q{q}.{1 if q == 7 else 2}"
            yield "range", case, f"Q{q}.3", f"R{shunt}.1"
            yield "range", case, f"R{shunt}.2", "PL11.4"
    if name in {"DIV", "DIV-LM399"}:
        for case in ["R38", "Rstress"]:
            yield "direct shunt", case, "PL8.1", "R38.1"
            yield "direct return", case, "R38.2", "PL8.2"
        for a, b in [("PL9.1", "FS1.2"), ("FS1.1", "SW4.13"), ("SW4.9", "SW3.13"),
                     ("SW3.9", "R38.1"), ("R38.2", "PL9.2")]:
            yield "fused range check", "R38", a, b
    if name in {"OUT8", "SSR8"}:
        for i in range(1, 9):
            for pin in [1, 2]:
                if name == "SSR8":
                    yield "resistive AC load", "Rssr", f"PL{i}.{pin}", f"U{i}.{pin}"
                else:
                    yield "resistive DC load", "Rload", f"PL{i}.{pin}", f"Q{i}.{pin+1}"
    if name == "ACV-MANUAL":
        for a, b in [("PL2.2", "L2.1"), ("L2.2", "UA1.1"), ("UA1.2", "PL2.1")]:
            yield "input allowance", "Racv", a, b
    if name == "DA12-8":
        yield "sample step", "R11", "U1.1", "R11.1"
        yield "sample step", "R11", "R11.2", "U3.8"
        for pin, cap in zip([4, 5, 6, 7, 12, 11, 10, 9], [9, 15, 14, 8, 7, 13, 12, 6]):
            yield "sample step bound", "R11", f"U3.{pin}", f"C{cap}.1"
    if name in {"PM8", "IO8-32", "ADC192"}:
        for resistor, pin in {"PM8": [(10, 6), (11, 5)], "IO8-32": [(10, 3), (11, 4)],
                              "ADC192": [(1, 2), (2, 1)]}[name]:
            header = "PL6" if name == "IO8-32" else "PL1"
            yield "local pull-up only", "Rpull" if name == "IO8-32" else "Rpanel", f"R{resistor}.2", f"{header}.{pin}"
    # Transport what-ifs only. These cannot establish a board's actual consumption.
    for net, pads in sorted(board.nets.items()):
        rail = net.rsplit("/", 1)[-1]
        if len(pads) < 2 or rail not in {"AGnd", "DGnd", "V++", "V--", "V+", "V-", "DVcc", "AVcc", "DVgl+", "VccoF", "VccInt"}:
            continue
        fixture = "Raux" if rail in {"AGnd", "V++", "V--", "V+", "V-"} else "Rlogic"
        if name in {"ADC192", "AD16-8", "DA12-8", "DCG-FIX", "PM8", "JTAG", "TRMSC"}:
            fixture = "Rcard"
        if name in {"ADA-IO", "FPGA"}:
            fixture = "Rcore" if rail == "VccInt" else "Rslot"
        _, a, b = span(pads)
        yield "rail sensitivity", fixture, short(a), short(b)


def short(label):
    return label.split(".", 1)[1].replace(":", ".")


def span(pads):
    return max((distance(p, q), a, b) for a, p in pads for b, q in pads)


def status(name, net, pads, selected):
    if len(pads) < 2:
        return "single pad"
    if name == "FPGA" and any(".CONN" in pin and re.search(r":[ab]\d+$", pin) for pin, _ in pads):
        return "review FPGA card compatibility"
    if name in {"DCG", "DCG-12"} and any(pin in ("DCG.PL7:2", "DCG.PL7:3") for pin, _ in pads):
        return "Kelvin"
    if name == "EDL" and any(pin in ("EDL.PL11:2", "EDL.PL11:3") for pin, _ in pads):
        return "Kelvin"
    if selected:
        return "branch case" if any("sensitivity" not in row[2] for row in selected) else "sensitivity only"
    return "needs load"


def probe_board(board, exe, work):
    """Solve independent two-terminal copper coupons, one for each routed candidate."""
    deck = work / (board.name + ".sp")
    output = deck.with_suffix(".csv")
    lines = ["* 100 mA DC reference, each net is isolated from the assembly"]
    keys = {}
    for net, pads in sorted(board.nets.items()):
        if len(pads) < 2:
            continue
        length = span(pads)[0] * DETOUR
        resistance = RHO * length / (COPPER_MM * board.floor)
        i = len(keys)
        keys[f"V(N{i})"] = net, resistance
        lines += [f"* {net}", f"I{i} 0 n{i} 0.1", f"R{i} n{i} 0 {resistance:.12g}"]
    deck.write_text("\n".join(lines + [".OP", ".END", ""]), encoding="utf-8")
    subprocess.run([exe, "run", str(deck), "-o", str(output), "-f", "csv"],
                   check=True, stdout=subprocess.DEVNULL, timeout=60)
    solved = {}
    with output.open(encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["signal"] not in keys:
                continue
            net, r = keys[row["signal"]]
            drop = float(row["value"])
            if not math.isclose(drop, .1 * r, rel_tol=1e-6):
                raise ValueError((net, drop, r))
            solved[net] = drop
    if len(solved) != len(keys):
        raise ValueError(f"{board.name}: incomplete DC probe results")
    return solved


def inventory(board, loads, probes):
    branches = []
    grouped = defaultdict(list)
    for reason, fixture, a, b in cases(board):
        net, direct = board.branch(a, b)
        path = direct * DETOUR
        load = loads[fixture]
        row = [board.name, net, reason, fixture, a, b, path, load.rms, load.peak,
               *size(load, path, board.floor)]
        grouped[net].append(row)
        branches.append(row)
    summary = []
    for net, pads in sorted(board.nets.items()):
        selected = grouped[net]
        state = status(board.name, net, pads, selected)
        fields = [""] * 9
        if len(pads) > 1:
            direct, a, b = span(pads)
            path = direct * DETOUR
            resistance = RHO * path / (COPPER_MM * board.floor)
            thermal_cap = .048 * RISE_C**.44 * (board.floor * COPPER_MM / .0254**2)**.725
            drop = probes[net]
            fields = [a, b, path, board.floor, resistance*1000,
                      min(thermal_cap, DROP_V/resistance if resistance else math.inf),
                      drop*1000, drop*.1*1000, size(Load(.1, .1), path, board.floor)[2]]
        summary.append([board.name, net, state, len(pads), *fields, len(selected),
                        max((row[11] for row in selected), default=""),
                        " ".join(sorted(pin for pin, _ in pads))])
    return summary, branches


def write(folder, filename, header, rows):
    with (folder / filename).open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header.split())
        for row in rows:
            writer.writerow([f"{v:.6g}" if isinstance(v, float) else v for v in row])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rspice", default="rspice")
    parser.add_argument("--out", type=Path, default=HERE)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    nets, branches = [], []
    projects = sorted(KICAD.glob("*/*.kicad_pro"))
    with tempfile.TemporaryDirectory() as tmp:
        loads, bridges = simulate(args.rspice, Path(tmp))
        for project in projects:
            board = Board(project.with_suffix(".kicad_pcb"))
            probes = probe_board(board, args.rspice, Path(tmp))
            summary, rows = inventory(board, loads, probes)
            nets.extend(summary)
            branches.extend(rows)
    write(args.out, "bridges.csv", "case secondary_Vrms load_A bank_uF source_ohm mean_A rms_A peak_A bank_rms_A bank_peak_A first_cycle_peak_A", bridges)
    write(args.out, "branches.csv", "board net purpose fixture from_pin to_pin length_mm rms_A peak_A heat_mm drop_mm screen_mm peak_mV loss_mW", branches)
    write(args.out, "nets.csv", "board net status pads span_from span_to length_mm floor_mm floor_mOhm floor_DC_limit_A probe100mA_mV probe100mA_mW probe100mA_mm cases max_case_mm pins", nets)
    print(f"{len(projects)} boards, {len(nets)} nets, {len(branches)} branch cases")
    for state in sorted({row[2] for row in nets}):
        print(state, sum(row[2] == state for row in nets))


if __name__ == "__main__":
    main()
