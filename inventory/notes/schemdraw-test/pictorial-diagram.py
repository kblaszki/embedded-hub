#!/usr/bin/env python3
"""Pictorial hookup of the same HC-SR04 circuit as circuit-diagram.py.

schemdraw has no switch that redraws an Ic diagram as pictorial. This script
places pictorial.Breadboard and two elements drawn at 0.1 inch pin spacing.
There is no built-in HC-SR04 or Arduino Uno part.

Pins match lesson 24: Uno 5V to VCC, GND to GND, D10 to TRIG, D11 to ECHO.
The four sensor pins sit in column E, rows 14-17, so they are not shorted
together the way A-E of one row would be.
"""

from pathlib import Path

import schemdraw
from schemdraw import elements as elm
from schemdraw import pictorial
from schemdraw.pictorial.pictorial import LEAD_COLOR
from schemdraw.segments import Segment, SegmentCircle, SegmentPoly, SegmentText

POWER = '#D32F2F'
SIGNAL = '#E09B2D'
GROUND = '#1A1A1A'
INK = '#1C2430'

OUT_DIR = Path(__file__).resolve().parent / 'img'
PIN = pictorial.PINSPACING
MM = pictorial.MILLIMETER


class HcSr04(elm.Element):
    """HC-SR04 at breadboard scale. Anchor VCC sits in the first hole."""

    def __init__(self):
        super().__init__()
        names = ('VCC', 'TRIG', 'ECHO', 'GND')
        board_left = PIN * 0.85
        board_w = 45 * MM
        board_h = 20 * MM
        pin_span = 3 * PIN
        extra = (board_h - pin_span) / 2
        top = extra
        bottom = -pin_span - extra
        right = board_left + board_w
        self.segments.append(SegmentPoly(
            ((board_left, top), (right, top), (right, bottom), (board_left, bottom)),
            fill='#1B7A3A', color='#145C2C', lw=1, zorder=2,
        ))

        for index, name in enumerate(names):
            y = -index * PIN
            self.anchors[name] = (0, y)
            self.segments.append(Segment(((0, y), (board_left, y)), color=LEAD_COLOR, lw=5, zorder=3))
            self.segments.append(SegmentText(
                (board_left + 1.6 * MM, y), name,
                fontsize=8, align=('left', 'center'), color='white', zorder=4,
            ))
        radius = 7.5 * MM
        center_y = (top + bottom) / 2
        center_x = board_left + board_w * 0.62
        for dx, letter in ((-11 * MM, 'T'), (11 * MM, 'R')):
            center = (center_x + dx, center_y)
            self.segments.append(SegmentCircle(center, radius, fill='#D5D5D5', color='#666666', lw=1, zorder=4))
            self.segments.append(SegmentCircle(center, radius * 0.42, fill='#8A8A8A', color='#555555', lw=1, zorder=4))
            self.segments.append(SegmentText(
                (center_x + dx, center_y - radius - 1.2 * MM), letter,
                fontsize=8, align=('center', 'top'), color='white', zorder=4,
            ))


class ArduinoUno(elm.Element):
    """Uno-sized board with the digital and power headers this hookup uses."""

    def __init__(self):
        super().__init__()
        width = 68.6 * MM
        height = 53.4 * MM
        self.segments.append(SegmentPoly(
            ((0, 0), (width, 0), (width, -height), (0, -height)),
            fill='#00979D', color='#006D73', lw=1.5,
        ))
        self.segments.append(SegmentPoly(
            ((-4 * MM, -16 * MM), (0, -16 * MM), (0, -28 * MM), (-4 * MM, -28 * MM)),
            fill='#C0C0C0', color='#888888', lw=1,
        ))
        self.segments.append(SegmentCircle((width - 7 * MM, -height / 2), 4 * MM, fill='#222222', color='#111111', lw=1))
        self.segments.append(SegmentText(
            (width / 2, -height * 0.42), 'Arduino Uno',
            fontsize=13, align=('center', 'center'), color='white',
        ))

        y_digital = -3.2 * MM
        x0 = 26 * MM
        for index, name in enumerate(('D13', 'D12', 'D11', 'D10')):
            x = x0 + index * PIN
            self.anchors[name] = (x, y_digital)
            self.segments.append(SegmentCircle((x, y_digital), 0.9 * MM, fill='#222222', color='#111111', lw=0.6))
            if name == 'D11':
                self.segments.append(SegmentText(
                    (x, y_digital - 4.2 * MM), name,
                    fontsize=8, align=('center', 'center'), color='white',
                ))
            elif name == 'D10':
                self.segments.append(SegmentText(
                    (x, y_digital - 8.4 * MM), name,
                    fontsize=8, align=('center', 'center'), color='white',
                ))

        y_power = -height + 3.2 * MM
        for index, name in enumerate(('five_v', 'gnd')):
            x = x0 + index * PIN
            self.anchors[name] = (x, y_power)
            self.segments.append(SegmentCircle((x, y_power), 0.9 * MM, fill='#222222', color='#111111', lw=0.6))
            if name == 'five_v':
                self.segments.append(SegmentText(
                    (x - 4.5 * MM, y_power + 4.5 * MM), '5V',
                    fontsize=8, align=('right', 'center'), color='white',
                ))
            else:
                self.segments.append(SegmentText(
                    (x + 4.5 * MM, y_power + 4.5 * MM), 'GND',
                    fontsize=8, align=('left', 'center'), color='white',
                ))


def wire(drawing, points, color):
    start = points[0]
    for end in points[1:]:
        drawing.add(elm.Wire('-').at(start).to(end).color(color).linewidth(3.5))
        start = end


def main():
    drawing = schemdraw.Drawing(show=False, bgcolor='white', canvas='svg')
    board = drawing.add(pictorial.Breadboard())
    drawing.add(HcSr04().anchor('VCC').at(board.E14))
    uno = drawing.add(ArduinoUno().at((-11.2, 0.15)))

    gutter = (board.L2_14.x + board.A14.x) / 2
    above = board.A1.y + PIN * 3.2

    wire(drawing, [uno.five_v, (board.L1_4.x - PIN, uno.five_v.y), (board.L1_4.x - PIN, board.L1_4.y), board.L1_4], POWER)
    wire(drawing, [uno.gnd, (board.L2_4.x - PIN * 2.2, uno.gnd.y), (board.L2_4.x - PIN * 2.2, board.L2_4.y), board.L2_4], GROUND)

    hop = PIN * 0.55
    wire(drawing, [board.L1_13, (board.L1_13.x, board.L1_13.y + hop), (board.A14.x, board.A14.y + hop), board.A14], POWER)
    wire(drawing, [board.L2_16, board.A17], GROUND)

    wire(drawing, [uno.D10, (uno.D10.x, above + PIN), (gutter, above + PIN), (gutter, board.A15.y), board.A15], SIGNAL)
    wire(drawing, [uno.D11, (uno.D11.x, above), (gutter - PIN, above), (gutter - PIN, board.A16.y), board.A16], SIGNAL)

    drawing.add(elm.Label().at((-10.4, 3.15)).label('HC-SR04 on a breadboard', fontsize=16, color=INK))
    for index, (color, word) in enumerate((
        (POWER, 'power'),
        (SIGNAL, 'signal'),
        (GROUND, 'ground'),
    )):
        y = 2.55 - index * 0.38
        drawing.add(elm.Line().at((-10.6, y)).tox(-10.05).color(color).linewidth(3))
        drawing.add(elm.Label().at((-9.9, y)).label(word, fontsize=11, color=INK, halign='left'))

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = OUT_DIR / 'pictorial-diagram.svg'
    drawing.save(svg_path, transparent=False)
    paint_white(svg_path)
    drawing.fig = None
    drawing.canvas = 'matplotlib'
    drawing.save(OUT_DIR / 'pictorial-diagram.png', transparent=False, dpi=144)


def paint_white(path):
    text = path.read_text()
    view = text.split('viewBox="', 1)[1].split('"', 1)[0].split()
    x, y, width, height = view
    rect = f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="#ffffff"/>'
    end = text.find('>')
    path.write_text(text[: end + 1] + rect + text[end + 1 :])


if __name__ == '__main__':
    main()
