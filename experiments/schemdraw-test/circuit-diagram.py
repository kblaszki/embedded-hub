#!/usr/bin/env python3
"""House-style hookup figure for the HC-SR04 test note.

Pins match the lesson 24 sketch: Uno 5V to VCC, GND to GND, D10 to TRIG,
D11 to ECHO. Power comes from the Uno 5V pin, not a battery pack.
"""

from pathlib import Path

import schemdraw
from schemdraw import elements as elm

POWER = '#D32F2F'
SIGNAL = '#E09B2D'
GROUND = '#1A1A1A'
INK = '#1C2430'
UNO_FILL = '#D7E8F7'
SENSOR_FILL = '#E5F2D6'

OUT_DIR = Path(__file__).resolve().parent / 'img'
SPACING = 1.15
PAD = 0.55
LEAD = 0.4


def block(title, pins, fill, right_side=False):
    ic = elm.Ic(pins=pins, edgepadW=2.2)
    ic.side('L', spacing=SPACING, pad=PAD, leadlen=LEAD, label_size=12, pinlabel_size=11)
    if right_side:
        ic.side('R', spacing=SPACING, pad=PAD, leadlen=LEAD, label_size=12, pinlabel_size=11)
    return (
        ic.fill(fill)
        .color(INK)
        .linewidth(1.5)
        .label(title, loc='top', fontsize=14, color=INK)
    )


def rail(drawing, start, end, color):
    drawing.add(elm.Line().at(start).to(end).color(color).linewidth(2.5))


def drop(drawing, pin, rail_y, color):
    tip = (pin.x, rail_y)
    drawing.add(elm.Line().at(pin).to(tip).color(color).linewidth(2.5))
    drawing.add(elm.Dot(radius=0.06).at(tip).color(color).fill(color))
    return tip


def main():
    uno = block(
        'Arduino Uno',
        [
            elm.IcPin(name='5V', side='left', slot='4/4'),
            elm.IcPin(name='GND', side='left', slot='1/4'),
            elm.IcPin(name='D10', side='right', slot='3/4'),
            elm.IcPin(name='D11', side='right', slot='2/4'),
        ],
        UNO_FILL,
        right_side=True,
    )
    sensor = block(
        'HC-SR04',
        [
            elm.IcPin(name='VCC', side='left', slot='4/4'),
            elm.IcPin(name='TRIG', side='left', slot='3/4'),
            elm.IcPin(name='ECHO', side='left', slot='2/4'),
            elm.IcPin(name='GND', side='left', slot='1/4'),
        ],
        SENSOR_FILL,
    )

    drawing = schemdraw.Drawing(show=False, bgcolor='white', canvas='svg')
    uno_el = drawing.add(uno.anchor('center').at((0, 0)))
    sensor_el = drawing.add(sensor.anchor('center').at((7.2, 0)))

    drawing.add(elm.Line().at(uno_el.D10).to(sensor_el.TRIG).color(SIGNAL).linewidth(2.5))
    drawing.add(elm.Line().at(uno_el.D11).to(sensor_el.ECHO).color(SIGNAL).linewidth(2.5))

    uno_5v = getattr(uno_el, '5V')
    sensor_gnd = sensor_el.GND
    # Clear the block titles that sit just above each chip.
    power_y = max(uno_5v.y, sensor_el.VCC.y) + 1.6
    ground_y = min(uno_el.GND.y, sensor_gnd.y) - 0.9
    left = min(uno_5v.x, uno_el.GND.x) - 0.35
    right = max(sensor_el.VCC.x, sensor_gnd.x) + 1.35

    rail(drawing, (left, power_y), (right, power_y), POWER)
    rail(drawing, (left, ground_y), (right, ground_y), GROUND)
    drop(drawing, uno_5v, power_y, POWER)
    drop(drawing, sensor_el.VCC, power_y, POWER)
    drop(drawing, uno_el.GND, ground_y, GROUND)
    drop(drawing, sensor_gnd, ground_y, GROUND)
    drawing.add(elm.Ground().at((right - 0.2, ground_y)).color(GROUND).scale(0.65))

    drawing.add(
        elm.Label()
        .at(((left + right) / 2, power_y + 1.7))
        .label('HC-SR04 on Arduino Uno', fontsize=16, color=INK)
    )
    legend_x = left
    for index, (color, word) in enumerate((
        (POWER, 'power'),
        (SIGNAL, 'signal'),
        (GROUND, 'ground'),
    )):
        y = power_y + 1.15 - index * 0.32
        drawing.add(elm.Line().at((legend_x, y)).tox(legend_x + 0.45).color(color).linewidth(3))
        drawing.add(elm.Label().at((legend_x + 0.55, y)).label(word, fontsize=11, color=INK, halign='left'))

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    svg_path = OUT_DIR / 'circuit-diagram.svg'
    drawing.save(svg_path, transparent=False)
    paint_white(svg_path)
    drawing.fig = None
    drawing.canvas = 'matplotlib'
    drawing.save(OUT_DIR / 'circuit-diagram.png', transparent=False, dpi=144)


def paint_white(path):
    """schemdraw only sets a CSS background, which many viewers ignore."""
    text = path.read_text()
    view = text.split('viewBox="', 1)[1].split('"', 1)[0].split()
    x, y, width, height = view
    rect = f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="#ffffff"/>'
    end = text.find('>')
    path.write_text(text[: end + 1] + rect + text[end + 1 :])


if __name__ == '__main__':
    main()
