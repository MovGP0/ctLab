"""Run with python -m unittest discover -s KiCad/trace-widths."""
import csv
import math
import unittest

import budget
import routed


class TraceTest(unittest.TestCase):
    def test_rpi_supply_loop(self):
        for project in ("RPI", "EFP-C6"):
            with self.subTest(project=project):
                self.check_supply_loop(budget.KICAD / project / "power")
        for project, pattern in budget.SUPPLIES:
            if project == "RPI":
                continue
            for panel in ("EFP", "EFP-C6"):
                with self.subTest(project=project, pattern=pattern, panel=panel):
                    folder = budget.KICAD / project / "power" / (pattern or "") / panel
                    self.check_supply_loop(folder)
                    with (folder / "signals.csv").open(encoding="utf-8") as file:
                        inputs = {r["to_pin"] for r in csv.DictReader(file) if r["to_pin"].startswith("PS1.")}
                    self.assertEqual(inputs, {"PS1." + pin for pin in budget.SUPPLIES[project, pattern][1:3]})

    def test_supply_patterns(self):
        # Independent top views in mm, measured from each module's upper-left corner.
        # Mean Well publishes a bottom view. RECOM position 3 is absent on single outputs.
        recom = {"1": (3.38, 9.84), "2": (3.38, 30.16), "4": (49.1, 20), "5": (49.1, 9.84)}
        irm = {"1": (4, 4.5), "2": (4, 10), "3": (65.5, 4.5), "4": (65.5, 13.5)}
        hlk = {"1": (3.35, 25.89), "2": (3.35, 20.81), "3": (54.15, 2.53), "4": (54.15, 10.15)}
        original = budget.Board(budget.KICAD / "RPI/RPI.kicad_pcb")
        for name, prefix, origin, drawing, order in (
            ("RPIF", "R", (63.15, 64.66), recom, "2145"),
            ("RPIF", "M", (53.5, 61), irm, "1234"),
            ("RPI8", "R", (63.15, 64.66), recom, "2145"),
            ("RPI8", "M", (53.5, 61), irm, "1234"),
            ("RPIR", "", (63.15, 64.66), recom, "2145"),
            ("RPIM", "", (53.5, 61), irm, "1234"),
            ("RPIC", "", (58.10, 56.75), hlk, "1234"),
        ):
            board = budget.Board(budget.KICAD / name / (name + ".kicad_pcb"))
            self.assertEqual(sum(p.startswith("PS1.") for p in board.pads), 8 if name in ("RPIF", "RPI8") else 4)
            for n, endpoint in zip(order, ("RT1.2", "PL3.2", "U1.6", "U1.2")):
                pad = "PS1." + prefix + n
                board.branch(pad, endpoint)
                (_, xy), = board.pads[pad]
                for actual, datum, expected in zip(xy, origin, drawing[n]):
                    self.assertAlmostEqual(actual - datum, expected)
            for pad, pads in original.pads.items():
                if pad.startswith(("PL", "U1.")):
                    for (net, (x, y)), (actual, pos) in zip(pads, board.pads[pad], strict=True):
                        if name == "RPI8":
                            if pad.startswith("U1."):
                                y = 200 - y
                            else:
                                dx, dy = {"PL1": (0, -65), "PL2": (15, -64),
                                          "PL3": (0, 0), "PL4": (0, 83.8)}[pad.split(".")[0]]
                                x, y = x + dx, y + dy
                        self.assertEqual(actual, net.replace("RPI.", f"{name}."))
                        self.assertAlmostEqual(pos[0], x)
                        self.assertAlmostEqual(pos[1], y)

    def check_supply_loop(self, folder):

        def table(name):
            with (folder / name).open(encoding="utf-8") as file:
                return list(csv.DictReader(file))

        cases = {r["case"]: r for r in table("supply.csv")}
        self.assertIn("pin4_only", cases)
        self.assertEqual(float(cases["pi3_host"]["panel_A"]), 0)
        self.assertAlmostEqual(float(cases["pi3_host"]["source_W"]), 12.60)
        self.assertAlmostEqual(float(cases["allocation"]["source_W"]), 19.25)
        for name, row in cases.items():
            self.assertEqual(row["result"], "OK", name)
            self.assertAlmostEqual(float(row["J8_2_A"]) + float(row["J8_4_A"]),
                                   float(row["pi_A"]), places=4)
            if not float(row["panel_A"]):
                continue
            mv = sum(float(row[key]) for key in ("carrier_panel_mV", "carrier_return_mV",
                     "efp_mV", "efp_return_mV", "FS2_mV", "XH_total_mV"))
            mv += 2 * float(row["wire_each_mV"])
            self.assertAlmostEqual(5 - mv/1000 - .4, float(row["VBUS_V"]), delta=1e-5)
        for row in table("segments.csv"):
            self.assertLessEqual(float(row["heat_mm"]), float(row["width_mm"]))
            self.assertAlmostEqual(float(row["drop_mV"]) * float(row["A"]),
                                   float(row["loss_mW"]), delta=.0001)
        signals = table("signals.csv")
        self.assertEqual(sum(row["to_pin"].startswith("PL4.") for row in signals), 44)
        for row in signals:
            self.assertEqual(row["result"], "OK", row)

    def test_waveshare_panel(self):
        board = budget.Board(budget.KICAD / "EFP-C6/EFP-C6.kicad_pcb")
        # USB down, looking at the screen. The vendor pin map shows the rear.
        for pin in range(1, 19):
            (_, (x, y)), = board.pads[f"U1.{pin}"]
            self.assertAlmostEqual(x-50, 30.48 if pin<=9 else 12.70)
            self.assertAlmostEqual(y-50, 16.545 + 2.54 * min(pin-1, 18-pin))
        for pin, endpoint in [(8,"PL1.3"), (9,"PL1.4"), (10,"D1.1"), (11,"PL1.2"),
                              (12,"R1.1"), (13,"SW1.A"), (14,"SW1.B"), (15,"SW1.S1")]:
            board.branch(f"U1.{pin}", endpoint)
        board.branch("PL1.1", "D1.2")

    def test_rpi_expansion_pinout(self):
        folder = budget.KICAD / "RPI"
        board = budget.Board(folder / "RPI.kicad_pcb")
        with (folder / "PL4.csv").open(encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual([int(row["PL4"]) for row in rows], list(range(1, 35)))
        # J8 physical pins in GPIO order, starting at GPIO2. Exclude both UARTs.
        j8 = [3, 5, 7, 29, 31, 26, 24, 21, 19, 23, 32, 33, 8, 10,
              36, 11, 12, 35, 38, 40, 15, 16, 18, 22, 37, 13]
        available = set(range(2, 28)) - {4, 5, 14, 15}
        for row in rows:
            pin = row["PL4"]
            net = "/" + row["Carrier net"]
            self.assertEqual([n for n, _ in board.pads["PL4." + pin]], [net])
            if net == "/DGnd":
                self.assertEqual((row["GPIO"], row["J8"]), ("", ""))
                continue
            gpio = int(row["GPIO"])
            self.assertIn(gpio, available)
            available.remove(gpio)
            self.assertEqual(net, f"/RPI.U1:GPIO{gpio}")
            self.assertEqual(row["J8"], str(j8[gpio - 2]))
            self.assertCountEqual([pad for pad, _ in board.nets[net]],
                                  ["RPI.PL4:" + pin, "RPI.U1:" + row["J8"]])
        self.assertFalse(available)

    def test_series_widths(self):
        a, b, c = (0, 0), (10, 0), (10, 5)
        graph = {(a, "F.Cu"): [((b, "F.Cu"), 10, .5)],
                 (b, "F.Cu"): [((b, "B.Cu"), 0, math.inf)],
                 (b, "B.Cu"): [((c, "B.Cu"), 5, 1)]}
        length, narrowest, ohms = routed.path_metrics(graph, a, c)
        self.assertEqual((length, narrowest), (15, .5))
        self.assertAlmostEqual(ohms, 25 * budget.RHO / budget.COPPER_MM)
        del graph[b, "F.Cu"][:]
        self.assertIsNone(routed.path_metrics(graph, a, c))

    def test_saved_routing_report(self):
        with (budget.HERE / "routed.csv").open(encoding="utf-8") as file:
            saved = list(csv.reader(file))[1:]
        expected = [[f"{x:.6g}" if isinstance(x, float) else x for x in row]
                    for row in routed.rows()]
        self.assertEqual(saved, expected)
        self.assertTrue(saved)
        for row in saved:
            if row[0] in {"ADA-IO", "JTAG"}:
                self.assertNotIn(row[-1], {"no complete segment path", "no tracks"})

    def test_constant_current(self):
        heat, drop, width, mv, mw = budget.size(budget.Load(2, 2), 100, .2)
        self.assertAlmostEqual(heat, .78144, places=4)
        self.assertAlmostEqual(drop, 2.20258, places=4)
        self.assertEqual(width, 2.25)
        self.assertAlmostEqual(mw, 2 * mv)
        self.assertLessEqual(mv, 50)
        self.assertEqual(budget.size(budget.Load(.01, .01), 1, .2)[2], .2)

    def test_irregular_sampling_and_window(self):
        # Linear ramp from -1 to +1. Window starts inside the first interval.
        rows = [{"time": t, "I(R)": t - 1} for t in (0, 1.3, 1.4, 2)]
        load, mean = budget.measure(rows, "r", 1)
        self.assertAlmostEqual(mean, .5)
        self.assertAlmostEqual(load.rms, math.sqrt(1/3))
        self.assertEqual(load.peak, 1)

    def test_inventory(self):
        expected = {}
        for path in budget.KICAD.glob("*/*.kicad_pcb"):
            board = budget.Board(path)
            for net, pads in board.nets.items():
                expected[board.name, net] = sorted(pin for pin, _ in pads)
            for _, _, a, b in budget.cases(board):
                board.branch(a, b)
        with (budget.HERE / "nets.csv").open(encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(len(expected), len(rows))
        for row in rows:
            self.assertEqual(row["pins"].split(), expected[row["board"], row["net"]])
            if int(row["pads"]) > 1:
                self.assertAlmostEqual(float(row["probe100mA_mV"]),
                                       float(row["floor_mOhm"]) * .1, places=4)
                self.assertEqual(float(row["probe100mA_mm"]) > float(row["floor_mm"]),
                                 float(row["probe100mA_mV"]) > 50)
            else:
                self.assertFalse(row["probe100mA_mV"])

    def test_changed_reservoir(self):
        board = budget.Board(budget.KICAD / "DCP" / "DCP.kicad_pcb")
        board.values["C17"] = "1000µ 63V"
        with self.assertRaisesRegex(ValueError, "DCP.C17"):
            list(budget.cases(board))

    def test_branch_losses(self):
        with (budget.HERE / "branches.csv").open(encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        self.assertTrue(rows)
        for row in rows:
            peak, rms, width, mv, mw = [float(row[k]) for k in
                ("peak_A", "rms_A", "screen_mm", "peak_mV", "loss_mW")]
            self.assertLessEqual(rms, peak)
            self.assertGreaterEqual(width, .2)
            self.assertLessEqual(mv, 50)
            self.assertTrue(math.isclose(mw, mv * rms**2 / peak, rel_tol=3e-5), row)

    def test_rectifier_charge_balance(self):
        with (budget.HERE / "bridges.csv").open(encoding="utf-8") as file:
            for row in csv.DictReader(file):
                load = float(row["load_A"])
                self.assertAlmostEqual(float(row["mean_A"]), load, delta=.005*load)
                ripple = math.sqrt(float(row["rms_A"])**2 - load**2)
                self.assertAlmostEqual(ripple, float(row["bank_rms_A"]), delta=.005*load)
