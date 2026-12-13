"""Run with python -m unittest discover -s KiCad/trace-widths."""
import csv
import math
import unittest

import budget
import routed


class TraceTest(unittest.TestCase):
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
