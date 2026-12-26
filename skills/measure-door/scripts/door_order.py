#!/usr/bin/env python3
"""Turn door measurements into an order that fits. Standard library only.

SPDX-License-Identifier: MIT
"""
import argparse
import re
import sys
from fractions import Fraction

STOCK_WIDTHS = [18, 20, 22, 24, 26, 28, 30, 32, 34, 36]
COMMON_WIDTHS = {24, 28, 30, 32, 36}
STOCK_HEIGHTS = [80, 84, 96]
JAMBS = [(Fraction(73, 16), "4-9/16 in. (2x4 wall, 1/2 in. drywall)"),
         (Fraction(105, 16), "6-9/16 in. (2x6 wall, 1/2 in. drywall)")]
RO_WIDTH = Fraction(2)
RO_HEIGHT = Fraction(5, 2)
RO_HEIGHT_MIN = Fraction(2)  # many interior units need no more than this


def parse(text):
    """Read 34, 34.125, 34 1/8, 34-1/8, 1/2, 2'8" or 2'8-1/2" as inches."""
    raw = str(text)
    s = raw.strip().lower().replace("\u2019", "'").replace("\u2032", "'")
    s = s.replace("\u201d", '"').replace("\u2033", '"').rstrip('."')
    s = re.sub(r"\s*in(ch(es)?)?$", "", s)
    feet = 0
    if "'" in s:
        head, s = s.split("'", 1)
        if not head.strip().isdigit():
            raise ValueError(f"can't read the measurement {raw!r}")
        feet = int(head)
        s = s.strip(' "-') or "0"
    m = re.fullmatch(r"(?:(\d+)[\s-]+)?(\d+)/(\d+)", s)
    if m:
        if int(m[3]) == 0:
            raise ValueError(f"can't read the measurement {raw!r}")
        value = Fraction(int(m[1] or 0)) + Fraction(int(m[2]), int(m[3]))
    elif re.fullmatch(r"\d+(\.\d+)?", s):
        value = Fraction(s)
    else:
        raise ValueError(f"can't read the measurement {raw!r}")
    value += 12 * feet
    if value <= 0:
        raise ValueError(f"the measurement must be more than zero: {raw!r}")
    return value


def show(value):
    """Print inches to the nearest 1/16."""
    sixteenths = round(value * 16)
    whole, rest = divmod(sixteenths, 16)
    if not rest:
        return f"{whole} in."
    part = Fraction(rest, 16)
    return f"{whole}-{part} in." if whole else f"{part} in."


def handing(use, view, hinges, swing=None):
    """Return (letters, words). 'push' = the door swings away from the viewer."""
    if use == "interior":
        if swing:
            raise ValueError("--swing is for exterior doors, so add --use exterior")
        # Outside of a room door is the side it swings away from.
        side = hinges if view == "push" else {"left": "right", "right": "left"}[hinges]
        return ("LH" if side == "left" else "RH",
                f"{side} hand: hinges on the {side} seen from the side the door swings away from")
    if swing not in ("in", "out"):
        raise ValueError("exterior doors need --swing in or --swing out")
    outside_view = "push" if swing == "in" else "pull"
    side = hinges if view == outside_view else {"left": "right", "right": "left"}[hinges]
    base = "LH" if side == "left" else "RH"
    letters = base if swing == "in" else base + "R"
    name = f"{side} hand" + ("" if swing == "in" else " reverse")
    return letters, f"{name}: hinges on the {side} seen from outside, opens {swing}ward"


def report(a):
    out, warn = [], []
    widths = [parse(x) for x in a.widths]
    heights = [parse(x) for x in a.heights]
    w, h = min(widths), min(heights)
    what = "Old door" if a.type == "slab" else "Rough opening"
    out.append(f"{what}, smallest width:  {show(w)}")
    out.append(f"{what}, smallest height: {show(h)}")
    for name, values in (("widths", widths), ("heights", heights)):
        if len(values) < 3:
            warn.append(f"Only {len(values)} of 3 {name} given. Measure the rest before ordering.")
        if max(values) - min(values) > Fraction(1, 4):
            warn.append(f"The {name} differ by {show(max(values) - min(values))}. Measure them again.")

    if a.diagonals:
        d1, d2 = (parse(x) for x in a.diagonals)
        gap = abs(d1 - d2)
        if gap > Fraction(1, 4):
            out.append(f"Square: no, diagonals differ by {show(gap)}")
            warn.append("The opening is out of square. A slab would inherit that. A pre-hung frame needs shimming.")
        else:
            out.append(f"Square: yes, within {show(gap)}" if gap else "Square: yes, diagonals match")
    else:
        warn.append("No diagonals given, so squareness is unknown.")

    if a.type == "prehung":
        fits_w = [x for x in STOCK_WIDTHS if x + RO_WIDTH <= w]
        fits_h = [x for x in STOCK_HEIGHTS if x + RO_HEIGHT_MIN <= h]
        if fits_w and fits_h:
            bw, bh = fits_w[-1], fits_h[-1]
            out.append(f"Largest stock door that fits: {bw} x {bh} in. "
                       f"(needs about {show(bw + RO_WIDTH)} x {show(bh + RO_HEIGHT)})")
            if bw not in COMMON_WIDTHS:
                warn.append(f"{bw} in. is a less common stock width. Check that the seller carries it.")
            if h < bh + RO_HEIGHT:
                warn.append(f"The height is {show(bh + RO_HEIGHT - h)} under the usual allowance. Many interior units "
                            "need only door + 2 in. Check the unit height on the maker's sheet.")
            elif h - bh - RO_HEIGHT < Fraction(1, 4):
                warn.append("There's almost no spare height. Check the lowest point and any flooring still to come.")
            if w - bw - RO_WIDTH >= 24:
                warn.append("This is wide enough for a pair or a door with a sidelight. This script sizes single doors only.")
            for label, spare in (("width", w - bw - RO_WIDTH), ("height", h - bh - RO_HEIGHT)):
                if spare > Fraction(3, 4):
                    warn.append(f"{show(spare)} of extra {label} is left over. Plan to fill it or order a made-to-size unit.")
        else:
            warn.append("No stock size fits with the usual allowance. Ask for a made-to-size unit, "
                        "or check that you measured the rough opening and not the old door.")
        warn.append("Use the rough opening on the door maker's sheet if it differs from this allowance.")
        if a.wall:
            wall = parse(a.wall)
            match = [label for size, label in JAMBS if abs(size - wall) <= Fraction(1, 16)]
            if match:
                out.append(f"Jamb depth: {match[0]}")
            else:
                out.append(f"Jamb depth: {show(wall)}, not a common stock depth")
                warn.append("Order a jamb made to this depth, or a narrower one with an extension.")
        else:
            warn.append("No wall thickness given, so the jamb depth is still open.")
    else:
        out.append(f"Order the slab at {show(w)} x {show(h)}, matched to the old door")
        if w not in STOCK_WIDTHS or h not in STOCK_HEIGHTS:
            warn.append("This isn't a stock size. Check the maker's trimming limit before buying a larger slab.")
        if a.backset:
            b = parse(a.backset)
            out.append(f"Backset: {show(b)}")
            if b not in (Fraction(19, 8), Fraction(11, 4)):
                warn.append("Backset is normally 2-3/8 or 2-3/4 in. Measure from the door edge to the center of the hole.")
        else:
            warn.append("No backset given. The latch has to line up with the old strike.")
        warn.append("Copy the hinge positions from the top of the old door before ordering.")

    if a.view and a.hinges:
        letters, words = handing(a.use, a.view, a.hinges, a.swing)
        out.append(f"Hand: {letters} ({words})")
        warn.append("Have the seller confirm the hand against a drawing. Shops label it differently.")
    else:
        warn.append("The hand isn't worked out yet. Give --view and --hinges.")
    return out, warn


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--type", choices=["slab", "prehung"], required=True)
    p.add_argument("--use", choices=["interior", "exterior"], default="interior")
    p.add_argument("--widths", nargs="+", required=True, help="top, middle, bottom")
    p.add_argument("--heights", nargs="+", required=True, help="left, middle, right")
    p.add_argument("--diagonals", nargs=2)
    p.add_argument("--wall", help="jamb depth to match: wall thickness, without stucco or siding on most exterior walls")
    p.add_argument("--backset")
    p.add_argument("--view", choices=["push", "pull"],
                   help="push: the door swings away from you; pull: toward you")
    p.add_argument("--hinges", choices=["left", "right"], help="hinge side from where you stand")
    p.add_argument("--swing", choices=["in", "out"], help="exterior doors only")
    a = p.parse_args(argv)
    try:
        out, warn = report(a)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print("\n".join(out))
    if warn:
        print("\nBefore ordering:")
        print("\n".join(f"- {x}" for x in warn))
    return 0


if __name__ == "__main__":
    sys.exit(main())
