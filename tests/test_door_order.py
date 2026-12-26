# SPDX-License-Identifier: MIT
import contextlib
import importlib.util
import io
import unittest
from fractions import Fraction
from pathlib import Path

PATH = Path(__file__).parents[1] / "skills/measure-door/scripts/door_order.py"
spec = importlib.util.spec_from_file_location("door_order", PATH)
d = importlib.util.module_from_spec(spec)
spec.loader.exec_module(d)


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = d.main(list(args))
    return code, out.getvalue(), err.getvalue()


class Parse(unittest.TestCase):
    def test_formats(self):
        for text, want in {"34": 34, "34.125": Fraction(273, 8), "34 1/8": Fraction(273, 8),
                           "34-1/8": Fraction(273, 8), '34 1/8"': Fraction(273, 8), "1/2": Fraction(1, 2),
                           "2'8\"": 32, "6'8": 80, "2' 8-1/2\"": Fraction(65, 2), "3'": 36,
                           "34 in": 34, "34 in.": 34, "34 inches": 34}.items():
            self.assertEqual(d.parse(text), want, text)

    def test_rejects_nonsense(self):
        for text in ("wide", "", "1/0", "-3", "0", "3 4", "x'8"):
            with self.assertRaises(ValueError, msg=text):
                d.parse(text)

    def test_show(self):
        self.assertEqual(d.show(Fraction(273, 8)), "34-1/8 in.")
        self.assertEqual(d.show(Fraction(1, 4)), "1/4 in.")
        self.assertEqual(d.show(Fraction(80)), "80 in.")


class Handing(unittest.TestCase):
    def test_interior_two_views_agree(self):
        self.assertEqual(d.handing("interior", "push", "left")[0], "LH")
        self.assertEqual(d.handing("interior", "pull", "right")[0], "LH")
        self.assertEqual(d.handing("interior", "push", "right")[0], "RH")
        self.assertEqual(d.handing("interior", "pull", "left")[0], "RH")

    def test_exterior(self):
        self.assertEqual(d.handing("exterior", "push", "left", "in")[0], "LH")
        self.assertEqual(d.handing("exterior", "pull", "right", "in")[0], "LH")
        self.assertEqual(d.handing("exterior", "pull", "left", "out")[0], "LHR")
        self.assertEqual(d.handing("exterior", "push", "left", "out")[0], "RHR")

    def test_exterior_needs_swing(self):
        with self.assertRaises(ValueError):
            d.handing("exterior", "push", "left")


class Report(unittest.TestCase):
    def test_prehung(self):
        code, out, _ = run("--type", "prehung", "--widths", "34 1/8", "34", "34 1/16",
                           "--heights", "82 1/2", "82 5/8", "82 1/2", "--diagonals", "89 1/4", "89 3/8",
                           "--wall", "4 9/16", "--view", "pull", "--hinges", "right")
        self.assertEqual(code, 0)
        for text in ("32 x 80", "Square: yes", "4-9/16", "Hand: LH"):
            self.assertIn(text, out)

    def test_racked_and_plaster(self):
        _, out, _ = run("--type", "prehung", "--widths", "34", "--heights", "82.5",
                        "--diagonals", "89", "89 1/2", "--wall", "5 1/4")
        for text in ("Square: no", "Only 1 of 3 widths", "not a common stock depth"):
            self.assertIn(text, out)

    def test_standard_82_inch_opening_is_not_custom(self):
        _, out, _ = run("--type", "prehung", "--widths", "34", "--heights", "82")
        self.assertIn("32 x 80", out)
        self.assertIn("1/2 in. under the usual allowance", out)

    def test_wide_opening(self):
        _, out, _ = run("--type", "prehung", "--widths", "74", "--heights", "82.5")
        self.assertIn("wide enough for a pair", out)

    def test_swing_without_exterior_is_an_error(self):
        code, _, err = run("--type", "prehung", "--widths", "34", "--heights", "82.5",
                           "--view", "push", "--hinges", "left", "--swing", "out")
        self.assertEqual(code, 2)
        self.assertIn("--use exterior", err)

    def test_too_small(self):
        _, out, _ = run("--type", "prehung", "--widths", "19", "--heights", "80")
        self.assertIn("No stock size fits", out)

    def test_slab(self):
        _, out, _ = run("--type", "slab", "--widths", "29 7/8", "30", "30", "--heights", "80", "80", "80",
                        "--backset", "2 3/8")
        self.assertIn("29-7/8 in. x 80 in.", out)
        self.assertIn("isn't a stock size", out)
        self.assertNotIn("normally 2-3/8", out)

    def test_bad_input_is_an_error(self):
        code, _, err = run("--type", "slab", "--widths", "wide", "--heights", "80")
        self.assertEqual(code, 2)
        self.assertIn("can't read", err)


if __name__ == "__main__":
    unittest.main()
