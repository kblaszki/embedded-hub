#!/usr/bin/env python3
"""Report wiring SVGs whose nets share a collinear run.

A right-angle crossing is fine. Two wires on the same line are not.
Overlap shorter than 18 px is treated as a shared pin stub.
"""

import glob
import re
import sys

STUB = 18.0


def points(d):
    nums = [float(n) for n in re.findall(r"[-+]?\d*\.?\d+", d)]
    pts = [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]
    out = []
    for p in pts:
        if not out or abs(p[0] - out[-1][0]) > 0.4 or abs(p[1] - out[-1][1]) > 0.4:
            out.append(p)
    return out


def overlap(a, b, c, d):
    lo = max(min(a, b), min(c, d))
    hi = min(max(a, b), max(c, d))
    return hi - lo


def hits(path):
    text = open(path, encoding="utf-8").read()
    found = re.findall(
        r'<path d="([^"]+)"[^>]*stroke="(#[0-9A-Fa-f]+)"[^>]*stroke-width="([^"]+)"',
        text,
    )
    wires = []
    for d, stroke, width in found:
        if stroke.lower() == "#f4f6f8":
            continue
        try:
            if float(width) < 2.5:
                continue
        except ValueError:
            continue
        wires.append(points(d))
    bad = []
    for i, pts in enumerate(wires):
        for j in range(i + 1, len(wires)):
            other = wires[j]
            for a, b in zip(pts, pts[1:]):
                for c, d in zip(other, other[1:]):
                    if abs(a[1] - b[1]) < 0.8 and abs(c[1] - d[1]) < 0.8 and abs(a[1] - c[1]) < 1.5:
                        length = overlap(a[0], b[0], c[0], d[0])
                        if length > STUB:
                            bad.append(("H", round(a[1], 1), round(length, 1)))
                    elif abs(a[0] - b[0]) < 0.8 and abs(c[0] - d[0]) < 0.8 and abs(a[0] - c[0]) < 1.5:
                        length = overlap(a[1], b[1], c[1], d[1])
                        if length > STUB:
                            bad.append(("V", round(a[0], 1), round(length, 1)))
    return bad


def main(argv):
    paths = argv or sorted(glob.glob("inventory/notes/images/*-wiring.svg"))
    failed = 0
    for path in paths:
        bad = hits(path)
        if bad:
            failed += 1
            worst = max(item[2] for item in bad)
            print(f"overlap {len(bad):3d}  worst {worst:6.0f}px  {path}")
        elif argv:
            print(f"ok  {path}")
    if not argv:
        print(f"{failed} file(s) with shared wire runs")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
