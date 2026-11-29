#!/usr/bin/env python3
"""
Bilingual (EN + PL) IEEE/IEC electrical schematic generator (dual SVG + 2x-supersampled PNG).

Renders authentic KiCad / schemdraw-style black-ink electrical schematics with engineering
symbols (resistors, LEDs, diodes, BJTs, potentiometers, pushbuttons, motors, buzzers, IC blocks,
VCC rails, GND symbols, junction dots, notes box, auto-fitted title block) identically to BOTH:
  - crisp scalable vector SVG
  - 2x supersampled anti-aliased PNG

Outputs:
  - lessons/components/images/schematics/NN-*.png      (30 EN PNG schematics)
  - lessons/components/images/schematics/pl/NN-*.png   (30 PL PNG schematics)
  - lessons/kit-01-uno/images/schematics/NN-*.png      (20 EN Kit 01 PNG schematics)
  - lessons/kit-03-4wd/images/schematics/NN-*.png      (10 EN Kit 03 PNG schematics)
  - lessons/kit-03-4wd/images/schematics/pl/NN-*.png   (10 PL Kit 03 PNG schematics)

Usage:
    python3 scripts/render-schematics.py
"""
from __future__ import annotations

import math
import os
import sys
from xml.sax.saxutils import escape as xml_escape

from PIL import Image, ImageDraw, ImageFont

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)
from schematics_pl import PL_TRANSLATIONS

ROOT = os.path.dirname(SCRIPT_DIR)
COMP_PNG_EN = os.path.join(ROOT, "lessons", "components", "images", "schematics")
COMP_PNG_PL = os.path.join(ROOT, "lessons", "components", "images", "schematics", "pl")
KIT1_PNG_EN = os.path.join(ROOT, "lessons", "kit-01-uno", "images", "schematics")
KIT3_PNG_EN = os.path.join(ROOT, "lessons", "kit-03-4wd", "images", "schematics")
KIT3_PNG_PL = os.path.join(ROOT, "lessons", "kit-03-4wd", "images", "schematics", "pl")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_MONO = os.path.join(FONT_DIR, "DejaVuSansMono.ttf")
F_MONO_B = os.path.join(FONT_DIR, "DejaVuSansMono-Bold.ttf")

# Engineering palette (KiCad / schemdraw aesthetic)
BG = (255, 255, 255)
GRID = (238, 242, 246)
INK = (15, 23, 42)          # Deep charcoal wire/symbol ink
WIRE_SIG = (15, 118, 110)   # Engineering teal for signal wires
WIRE_PWR = (185, 28, 28)    # Engineering red for VCC rails
WIRE_GND = (30, 41, 59)     # Dark slate for GND
IC_FILL = (254, 252, 232)   # Classic KiCad pale yellow IC fill
IC_STROKE = (153, 27, 27)   # Classic KiCad maroon IC outline
LBL_REF = (29, 78, 216)     # Reference designators (R1, Q1, U1)
LBL_VAL = (51, 65, 85)      # Values (220 Ohm, 10k, S8050)
NOTE_BG = (248, 250, 252)
FRAME = (100, 116, 139)


def rgb_hex(c: tuple[int, int, int]) -> str:
    return f"#{c[0]:02x}{c[1]:02x}{c[2]:02x}"


def _font_svg_attrs(font_path: str, pt: float) -> tuple[str, str, float]:
    is_mono = "Mono" in font_path
    is_bold = "Bold" in font_path
    fam = "'DejaVu Sans Mono', Consolas, monospace" if is_mono else "'DejaVu Sans', Arial, sans-serif"
    weight = "700" if is_bold else "400"
    return fam, weight, pt


CURRENT_LANG = "en"


class SchemCanvas:
    """Dual-backend (native SVG + 2x supersampled PNG) bilingual IEEE/KiCad schematic canvas."""

    def __init__(self, title: str, subtitle: str, sheet_id: str, voltage: str = "5 V Logic", lang: str | None = None):
        self.S = 2  # Supersampling scale for PNG
        self.W, self.H = 1000, 580
        self.lang = lang or CURRENT_LANG
        self.img = Image.new("RGB", (self.W * self.S, self.H * self.S), BG)
        self.d = ImageDraw.Draw(self.img)
        self.svg: list[str] = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}">',
            f'  <rect x="0" y="0" width="{self.W}" height="{self.H}" fill="{rgb_hex(BG)}"/>',
        ]

        # Font specs: (path, logical_pt) paired with cached Pillow font
        self._font_cache: dict[tuple[str, float], ImageFont.FreeTypeFont] = {}
        self.f_title = (F_SANS_B, 16.0)
        self.f_sub = (F_SANS, 11.0)
        self.f_ic = (F_SANS_B, 13.0)
        self.f_ic_sub = (F_SANS, 10.0)
        self.f_pin = (F_MONO_B, 10.5)
        self.f_ref = (F_MONO_B, 11.0)
        self.f_val = (F_SANS, 10.5)
        self.f_sm = (F_SANS, 9.5)

        self._draw_sheet_frame(title, subtitle, sheet_id, voltage)

    def _tr(self, s: str) -> str:
        if self.lang != "pl" or not s:
            return s
        return PL_TRANSLATIONS.get(s, s)

    def _pil_font(self, spec: tuple[str, float]) -> ImageFont.FreeTypeFont:
        key = (spec[0], round(spec[1], 2))
        if key not in self._font_cache:
            self._font_cache[key] = ImageFont.truetype(spec[0], spec[1] * self.S)
        return self._font_cache[key]

    def _p(self, x: float, y: float) -> tuple[float, float]:
        return (x * self.S, y * self.S)

    def _fit_font(self, text: str, font_path: str, max_pt: float, min_pt: float, max_w: float) -> tuple[str, float]:
        pt = max_pt
        while pt > min_pt:
            f = self._pil_font((font_path, pt))
            if self.d.textlength(text, font=f) <= max_w * self.S:
                return (font_path, pt)
            pt -= 0.5
        return (font_path, min_pt)

    # --- Dual-backend low-level geometry primitives ---
    def _line(self, x1: float, y1: float, x2: float, y2: float, color=WIRE_SIG, width: float = 2.2) -> None:
        self.d.line([self._p(x1, y1), self._p(x2, y2)], fill=color, width=max(1, int(round(width * self.S))))
        self.svg.append(
            f'  <line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
            f'stroke="{rgb_hex(color)}" stroke-width="{width:.2f}" stroke-linecap="round"/>'
        )

    def _rect(self, x0: float, y0: float, x1: float, y1: float, fill=None, outline=INK, width: float = 1.0) -> None:
        S = self.S
        self.d.rectangle(
            [x0 * S, y0 * S, x1 * S, y1 * S],
            fill=fill,
            outline=outline,
            width=max(1, int(round(width * S))) if outline else 0,
        )
        f_attr = rgb_hex(fill) if fill else "none"
        s_attr = f' stroke="{rgb_hex(outline)}" stroke-width="{width:.2f}"' if outline else ""
        self.svg.append(
            f'  <rect x="{x0:.1f}" y="{y0:.1f}" width="{(x1-x0):.1f}" height="{(y1-y0):.1f}" fill="{f_attr}"{s_attr}/>'
        )

    def _ellipse(self, x0: float, y0: float, x1: float, y1: float, fill=None, outline=None, width: float = 1.5) -> None:
        S = self.S
        self.d.ellipse(
            [x0 * S, y0 * S, x1 * S, y1 * S],
            fill=fill,
            outline=outline,
            width=max(1, int(round(width * S))) if outline else 0,
        )
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
        f_attr = rgb_hex(fill) if fill else "none"
        s_attr = f' stroke="{rgb_hex(outline)}" stroke-width="{width:.2f}"' if outline else ""
        self.svg.append(
            f'  <ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{f_attr}"{s_attr}/>'
        )

    def _polygon(self, pts: list[tuple[float, float]], fill=None, outline=None, width: float = 1.8) -> None:
        S = self.S
        self.d.polygon(
            [self._p(px, py) for px, py in pts],
            fill=fill,
            outline=outline,
            width=max(1, int(round(width * S))) if outline else 0,
        )
        pts_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        f_attr = rgb_hex(fill) if fill else "none"
        s_attr = f' stroke="{rgb_hex(outline)}" stroke-width="{width:.2f}" stroke-linejoin="round"' if outline else ""
        self.svg.append(f'  <polygon points="{pts_str}" fill="{f_attr}"{s_attr}/>')

    def _draw_sheet_frame(self, title: str, subtitle: str, sheet_id: str, voltage: str) -> None:
        t_txt = self._tr(title)
        s_txt = self._tr(subtitle)
        v_txt = self._tr(voltage)
        sheet_lbl = f"{self._tr('Sheet ')}{sheet_id}"

        # Light engineering grid inside frame
        for gx in range(30, self.W - 20, 20):
            self._line(gx, 20, gx, self.H - 20, color=GRID, width=0.6)
        for gy in range(30, self.H - 20, 20):
            self._line(20, gy, self.W - 20, gy, color=GRID, width=0.6)

        # Double engineering border
        self._rect(14, 14, self.W - 14, self.H - 14, fill=None, outline=INK, width=2.0)
        self._rect(19, 19, self.W - 19, self.H - 19, fill=None, outline=FRAME, width=1.0)

        # Title block (bottom right, classic IEEE/KiCad style, auto-fitted text)
        tx0, ty0, tx1, ty1 = 560, 502, self.W - 19, self.H - 19
        div_x = tx1 - 118
        self._rect(tx0, ty0, tx1, ty1, fill=(255, 255, 255), outline=INK, width=2.0)
        self._line(tx0, ty0 + 29, tx1, ty0 + 29, color=FRAME, width=1.0)
        self._line(div_x, ty0 + 29, div_x, ty1, color=FRAME, width=1.0)

        f_t = self._fit_font(t_txt, F_SANS_B, 14.5, 9.0, (tx1 - tx0) - 20)
        f_s = self._fit_font(s_txt, F_SANS, 10.5, 7.5, (div_x - tx0) - 18)
        f_sh = self._fit_font(sheet_lbl, F_MONO_B, 10.5, 8.0, (tx1 - div_x) - 12)
        f_v = self._fit_font(v_txt, F_SANS, 9.5, 7.5, (tx1 - div_x) - 12)

        self.text(tx0 + 10, ty0 + 14.5, t_txt, font=f_t, fill=INK, anchor="lm", translate=False)
        self.text(tx0 + 10, ty0 + 44, s_txt, font=f_s, fill=LBL_VAL, anchor="lm", translate=False)
        self.text(div_x + 7, ty0 + 34, sheet_lbl, font=f_sh, fill=LBL_REF, anchor="la", translate=False)
        self.text(div_x + 7, ty0 + 48, v_txt, font=f_v, fill=WIRE_PWR if "3.3" in voltage else WIRE_SIG, anchor="la", translate=False)

    # --- Basic primitives ---
    def wire(self, x1: float, y1: float, x2: float, y2: float, color=WIRE_SIG, width: float = 2.2) -> None:
        self._line(x1, y1, x2, y2, color=color, width=width)

    def polywire(self, pts: list[tuple[float, float]], color=WIRE_SIG, width: float = 2.2) -> None:
        for a, b in zip(pts, pts[1:]):
            self.wire(a[0], a[1], b[0], b[1], color=color, width=width)

    def dot(self, x: float, y: float, color=INK, r: float = 3.6) -> None:
        self._ellipse(x - r, y - r, x + r, y + r, fill=color, outline=None, width=0)

    def text(
        self,
        x: float,
        y: float,
        txt: str,
        font=None,
        fill=INK,
        anchor: str = "la",
        translate: bool = True,
    ) -> None:
        out = self._tr(txt) if translate else txt
        spec = font or self.f_val
        self.d.text(self._p(x, y), out, font=self._pil_font(spec), fill=fill, anchor=anchor)

        fam, weight, pt = _font_svg_attrs(spec[0], spec[1])
        h_anc = {"l": "start", "m": "middle", "r": "end"}.get(anchor[0], "start")
        # Map Pillow vertical anchors (a=ascender/top, t=top, m=middle, b=bottom/baseline) to SVG dy
        v_code = anchor[1] if len(anchor) > 1 else "a"
        if v_code in ("a", "t"):
            dy_y = y + pt * 0.85
            dom = ""
        elif v_code == "m":
            dy_y = y + pt * 0.35
            dom = ""
        else:  # 'b'
            dy_y = y - pt * 0.15
            dom = ""
        self.svg.append(
            f'  <text x="{x:.1f}" y="{dy_y:.1f}" font-family="{fam}" font-size="{pt:.1f}" '
            f'font-weight="{weight}" fill="{rgb_hex(fill)}" text-anchor="{h_anc}"{dom}>'
            f'{xml_escape(out)}</text>'
        )

    def note_box(self, x: float, y: float, w: float, h: float, lines: list[str], title: str = "NOTES") -> None:
        w = min(w, 502)  # Keep clear of bottom-right title block (starts at x=560)
        self._rect(x, y, x + w, y + h, fill=NOTE_BG, outline=FRAME, width=1.0)
        self.text(x + 8, y + 6, self._tr(title), font=self.f_pin, fill=IC_STROKE, translate=False)
        for i, ln in enumerate(lines):
            t_ln = self._tr(ln)
            f_ln = self._fit_font(t_ln, F_SANS, 9.5, 7.5, w - 16)
            self.text(x + 8, y + 23 + i * 15, t_ln, font=f_ln, fill=LBL_VAL, translate=False)

    # --- Power & Ground ---
    def vcc(self, x: float, y: float, label: str = "+5V") -> None:
        self.wire(x, y, x, y - 16, color=WIRE_PWR, width=2.2)
        self.wire(x - 10, y - 16, x + 10, y - 16, color=WIRE_PWR, width=2.8)
        self.text(x, y - 22, label, font=self.f_pin, fill=WIRE_PWR, anchor="mb")

    def gnd(self, x: float, y: float, label: str = "") -> None:
        self.wire(x, y, x, y + 14, color=WIRE_GND, width=2.2)
        self.wire(x - 13, y + 14, x + 13, y + 14, color=WIRE_GND, width=2.4)
        self.wire(x - 8, y + 19, x + 8, y + 19, color=WIRE_GND, width=2.2)
        self.wire(x - 3.5, y + 24, x + 3.5, y + 24, color=WIRE_GND, width=2.0)
        if label:
            self.text(x, y + 29, label, font=self.f_sm, fill=WIRE_GND, anchor="mt")

    def net_flag(self, x: float, y: float, label: str, side: str = "right", color=WIRE_SIG) -> None:
        t_lbl = self._tr(label)
        tw = self.d.textlength(t_lbl, font=self._pil_font(self.f_pin)) / self.S
        w = max(44.0, tw + 18.0)
        if side == "right":
            pts = [(x, y), (x + 8, y - 8), (x + w, y - 8), (x + w, y + 8), (x + 8, y + 8)]
            tx = x + 11
            anc = "lm"
        else:
            pts = [(x, y), (x - 8, y - 8), (x - w, y - 8), (x - w, y + 8), (x - 8, y + 8)]
            tx = x - 11
            anc = "rm"
        self._polygon(pts, fill=(240, 253, 250), outline=color, width=1.6)
        self.text(tx, y, t_lbl, font=self.f_pin, fill=color, anchor=anc, translate=False)

    # --- IEEE Circuit Components ---
    def resistor_h(self, x1: float, x2: float, y: float, ref: str = "R1", val: str = "220 Ω") -> None:
        cx = (x1 + x2) / 2
        body = 42
        bx0, bx1 = cx - body / 2, cx + body / 2
        self.wire(x1, y, bx0, y, color=INK)
        self.wire(bx1, y, x2, y, color=INK)
        pts = [(bx0, y)]
        n = 6
        step = body / n
        for i in range(n):
            px = bx0 + (i + 0.5) * step
            py = y - 7 if i % 2 == 0 else y + 7
            pts.append((px, py))
        pts.append((bx1, y))
        self.polywire(pts, color=INK, width=2.2)
        if ref:
            self.text(cx, y - 11, ref, font=self.f_ref, fill=LBL_REF, anchor="mb")
        if val:
            self.text(cx, y + 12, val, font=self.f_val, fill=LBL_VAL, anchor="mt")

    def resistor_v(self, x: float, y1: float, y2: float, ref: str = "R1", val: str = "10 kΩ", side: str = "right") -> None:
        cy = (y1 + y2) / 2
        body = 42
        by0, by1 = cy - body / 2, cy + body / 2
        self.wire(x, y1, x, by0, color=INK)
        self.wire(x, by1, x, y2, color=INK)
        pts = [(x, by0)]
        n = 6
        step = body / n
        for i in range(n):
            py = by0 + (i + 0.5) * step
            px = x - 7 if i % 2 == 0 else x + 7
            pts.append((px, py))
        pts.append((x, by1))
        self.polywire(pts, color=INK, width=2.2)
        ox = 13 if side == "right" else -13
        anc = "lm" if side == "right" else "rm"
        if ref:
            self.text(x + ox, cy - 7, ref, font=self.f_ref, fill=LBL_REF, anchor=anc)
        if val:
            self.text(x + ox, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor=anc)

    def ldr_v(self, x: float, y1: float, y2: float, ref: str = "LDR1", val: str = "LDR") -> None:
        cy = (y1 + y2) / 2
        self._ellipse(x - 18, cy - 24, x + 18, cy + 24, fill=None, outline=INK, width=1.6)
        self.resistor_v(x, y1, y2, ref="", val="")
        for dy in (-9, 1):
            self._arrow(x - 36, cy + dy - 8, x - 20, cy + dy + 2, color=(217, 119, 6))
        self.text(x + 22, cy - 7, ref, font=self.f_ref, fill=LBL_REF, anchor="lm")
        self.text(x + 22, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor="lm")

    def thermistor_v(self, x: float, y1: float, y2: float, ref: str = "NTC1", val: str = "10 kΩ") -> None:
        cy = (y1 + y2) / 2
        self.resistor_v(x, y1, y2, ref=ref, val=val)
        self.wire(x - 14, cy + 16, x + 12, cy - 16, color=INK, width=1.8)
        self.wire(x - 14, cy + 16, x - 14, cy + 22, color=INK, width=1.8)
        self.text(x - 20, cy - 10, "-t°", font=self.f_sm, fill=INK, anchor="rm")

    def pot_v(self, x: float, y1: float, y2: float, ref: str = "RV1", val: str = "10 kΩ", wiper_dir: str = "right") -> tuple[float, float]:
        cy = (y1 + y2) / 2
        self.resistor_v(x, y1, y2, ref=ref, val=val, side="left" if wiper_dir == "right" else "right")
        if wiper_dir == "right":
            self._arrow(x + 26, cy, x + 8, cy, color=INK)
            return (x + 26, cy)
        else:
            self._arrow(x - 26, cy, x - 8, cy, color=INK)
            return (x - 26, cy)

    def _arrow(self, x1: float, y1: float, x2: float, y2: float, color=INK, width: float = 1.8) -> None:
        self.wire(x1, y1, x2, y2, color=color, width=width)
        ang = math.atan2(y2 - y1, x2 - x1)
        al = 7.5
        a1 = (x2 - al * math.cos(ang - 0.45), y2 - al * math.sin(ang - 0.45))
        a2 = (x2 - al * math.cos(ang + 0.45), y2 - al * math.sin(ang + 0.45))
        self._polygon([(x2, y2), a1, a2], fill=color, outline=None, width=0)

    def led_h(self, x1: float, x2: float, y: float, ref: str = "D1", val: str = "LED", color=(220, 38, 38)) -> None:
        cx = (x1 + x2) / 2
        self.wire(x1, y, cx - 10, y, color=INK)
        self.wire(cx + 10, y, x2, y, color=INK)
        tri = [(cx - 10, y - 9), (cx - 10, y + 9), (cx + 10, y)]
        self._polygon(tri, fill=(254, 242, 242), outline=INK, width=2.0)
        self.wire(cx + 10, y - 9, cx + 10, y + 9, color=INK, width=2.5)
        self._arrow(cx - 2, y - 12, cx + 6, y - 22, color=color, width=1.6)
        self._arrow(cx + 5, y - 9, cx + 13, y - 19, color=color, width=1.6)
        if ref:
            self.text(cx, y + 14, f"{ref} ({val})", font=self.f_sm, fill=LBL_REF, anchor="mt")

    def led_v(self, x: float, y1: float, y2: float, ref: str = "D1", val: str = "LED", color=(220, 38, 38)) -> None:
        cy = (y1 + y2) / 2
        self.wire(x, y1, x, cy - 10, color=INK)
        self.wire(x, cy + 10, x, y2, color=INK)
        tri = [(x - 9, cy - 10), (x + 9, cy - 10), (x, cy + 10)]
        self._polygon(tri, fill=(254, 242, 242), outline=INK, width=2.0)
        self.wire(x - 9, cy + 10, x + 9, cy + 10, color=INK, width=2.5)
        self._arrow(x + 11, cy - 3, x + 21, cy + 4, color=color, width=1.6)
        self._arrow(x + 11, cy + 5, x + 21, cy + 12, color=color, width=1.6)
        self.text(x - 14, cy - 6, ref, font=self.f_ref, fill=LBL_REF, anchor="rm")
        self.text(x - 14, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor="rm")

    def diode_up(self, x: float, y1: float, y2: float, ref: str = "D1", val: str = "1N4007") -> None:
        """Upward pointing flyback diode (cathode bar at top y1, anode at bottom y2)."""
        cy = (y1 + y2) / 2
        self.wire(x, y1, x, cy - 9, color=INK)
        self.wire(x, cy + 9, x, y2, color=INK)
        tri = [(x - 8, cy + 9), (x + 8, cy + 9), (x, cy - 9)]
        self._polygon(tri, fill=(241, 245, 249), outline=INK, width=2.0)
        self.wire(x - 8, cy - 9, x + 8, cy - 9, color=INK, width=2.4)
        self.text(x + 12, cy - 6, ref, font=self.f_ref, fill=LBL_REF, anchor="lm")
        self.text(x + 12, cy + 7, val, font=self.f_sm, fill=LBL_VAL, anchor="lm")

    def switch_h(self, x1: float, x2: float, y: float, ref: str = "SW1", val: str = "Pushbutton") -> None:
        cx = (x1 + x2) / 2
        self.wire(x1, y, cx - 14, y, color=INK)
        self.wire(cx + 14, y, x2, y, color=INK)
        self.dot(cx - 14, y, color=INK, r=2.8)
        self.dot(cx + 14, y, color=INK, r=2.8)
        self.wire(cx - 14, y, cx + 11, y - 12, color=INK, width=2.2)
        self.wire(cx - 1, y - 6, cx - 1, y - 17, color=INK, width=1.8)
        self.wire(cx - 8, y - 17, cx + 6, y - 17, color=INK, width=2.4)
        self.text(cx, y - 22, ref, font=self.f_ref, fill=LBL_REF, anchor="mb")
        self.text(cx, y + 11, val, font=self.f_val, fill=LBL_VAL, anchor="mt")

    def pushbutton_h(self, x1: float, x2: float, y: float, ref: str = "SW1", val: str = "Pushbutton") -> None:
        self.switch_h(x1, x2, y, ref, val)

    def switch_v(self, x: float, y1: float, y2: float, ref: str = "SW1", val: str = "BTN") -> None:
        cy = (y1 + y2) / 2
        self.wire(x, y1, x, cy - 14, color=INK)
        self.wire(x, cy + 14, x, y2, color=INK)
        self.dot(x, cy - 14, color=INK, r=2.8)
        self.dot(x, cy + 14, color=INK, r=2.8)
        self.wire(x, cy + 14, x + 12, cy - 11, color=INK, width=2.2)
        self.text(x + 18, cy - 6, ref, font=self.f_ref, fill=LBL_REF, anchor="lm")
        self.text(x + 18, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor="lm")

    def npn_bjt(self, cx: float, cy: float, ref: str = "Q1", val: str = "S8050 NPN") -> dict[str, tuple[float, float]]:
        r = 22
        self._ellipse(cx - r, cy - r, cx + r, cy + r, fill=(255, 255, 255), outline=INK, width=2.0)
        self.wire(cx - 28, cy, cx - 8, cy, color=INK, width=2.2)
        self.wire(cx - 8, cy - 12, cx - 8, cy + 12, color=INK, width=3.0)
        self.wire(cx - 8, cy - 5, cx + 10, cy - 15, color=INK, width=2.2)
        self.wire(cx + 10, cy - 15, cx + 10, cy - 30, color=INK, width=2.2)
        self._arrow(cx - 8, cy + 5, cx + 10, cy + 15, color=INK, width=2.2)
        self.wire(cx + 10, cy + 15, cx + 10, cy + 30, color=INK, width=2.2)
        self.text(cx + 26, cy - 7, ref, font=self.f_ref, fill=LBL_REF, anchor="lm")
        self.text(cx + 26, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor="lm")
        return {"B": (cx - 28, cy), "C": (cx + 10, cy - 30), "E": (cx + 10, cy + 30)}

    def motor(self, cx: float, cy: float, ref: str = "M1", val: str = "DC Motor") -> dict[str, tuple[float, float]]:
        r = 22
        self._ellipse(cx - r, cy - r, cx + r, cy + r, fill=(240, 249, 255), outline=INK, width=2.2)
        self.text(cx, cy, "M", font=self.f_title, fill=INK, anchor="mm", translate=False)
        self.wire(cx, cy - r, cx, cy - r - 12, color=INK)
        self.wire(cx, cy + r, cx, cy + r + 12, color=INK)
        self.text(cx + r + 8, cy - 6, ref, font=self.f_ref, fill=LBL_REF, anchor="lm")
        self.text(cx + r + 8, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor="lm")
        return {"top": (cx, cy - r - 12), "bot": (cx, cy + r + 12), "left": (cx - r, cy), "right": (cx + r, cy)}

    def buzzer(self, cx: float, cy: float, ref: str = "BZ1", val: str = "Buzzer") -> dict[str, tuple[float, float]]:
        S = self.S
        r = 18
        self.d.pieslice([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], 90, 270, fill=(241, 245, 249), outline=INK, width=int(2.0 * S))
        self.svg.append(
            f'  <path d="M {cx:.1f},{cy - r:.1f} A {r},{r} 0 0,0 {cx:.1f},{cy + r:.1f} Z" '
            f'fill="{rgb_hex((241, 245, 249))}" stroke="{rgb_hex(INK)}" stroke-width="2.0"/>'
        )
        self.wire(cx, cy - r, cx, cy + r, color=INK, width=2.2)
        self.wire(cx, cy - 10, cx + r, cy - 10, color=INK)
        self.wire(cx, cy + 10, cx + r, cy + 10, color=INK)
        self.text(cx - 22, cy - 6, ref, font=self.f_ref, fill=LBL_REF, anchor="rm")
        self.text(cx - 22, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor="rm")
        return {"p1": (cx + r, cy - 10), "p2": (cx + r, cy + 10)}

    def buzzer_v(self, x: float, y1: float, y2: float, ref: str = "BZ1", val: str = "Buzzer") -> None:
        """Vertical buzzer between signal (y1) and GND (y2) at column x."""
        S = self.S
        cy = (y1 + y2) / 2
        r = 16
        self.wire(x, y1, x, cy - r, color=INK)
        self.wire(x, cy + r, x, y2, color=INK)
        self.d.pieslice(
            [(x - r) * S, (cy - r) * S, (x + r) * S, (cy + r) * S],
            0, 180, fill=(241, 245, 249), outline=INK, width=int(2.0 * S),
        )
        self.svg.append(
            f'  <path d="M {x - r:.1f},{cy:.1f} A {r},{r} 0 0,1 {x + r:.1f},{cy:.1f} Z" '
            f'fill="{rgb_hex((241, 245, 249))}" stroke="{rgb_hex(INK)}" stroke-width="2.0"/>'
        )
        self.wire(x - r, cy, x + r, cy, color=INK, width=2.2)
        self.text(x + r + 8, cy - 6, ref, font=self.f_ref, fill=LBL_REF, anchor="lm")
        self.text(x + r + 8, cy + 8, val, font=self.f_val, fill=LBL_VAL, anchor="lm")

    def cap_v(self, x: float, y1: float, y2: float, ref: str = "C1", val: str = "100 nF") -> None:
        cy = (y1 + y2) / 2
        self.wire(x, y1, x, cy - 4, color=INK)
        self.wire(x, cy + 4, x, y2, color=INK)
        self.wire(x - 12, cy - 4, x + 12, cy - 4, color=INK, width=2.6)
        self.wire(x - 12, cy + 4, x + 12, cy + 4, color=INK, width=2.6)
        self.text(x + 16, cy - 6, ref, font=self.f_ref, fill=LBL_REF, anchor="lm")
        self.text(x + 16, cy + 7, val, font=self.f_sm, fill=LBL_VAL, anchor="lm")

    def ic_block(
        self,
        x: float,
        y: float,
        w: float,
        h: float,
        ref: str,
        name: str,
        left_pins: list[str] | None = None,
        right_pins: list[str] | None = None,
        fill=IC_FILL,
    ) -> dict[str, tuple[float, float]]:
        """KiCad/schemdraw IC box returning exact external stub endpoint coordinates keyed by original pin label."""
        self._rect(x, y, x + w, y + h, fill=fill, outline=IC_STROKE, width=2.0)
        self.text(x + 6, y - 5, ref, font=self.f_ref, fill=LBL_REF, anchor="lb")
        t_name = self._tr(name)
        f_nm = self._fit_font(t_name, F_SANS_B, 13.0, 9.0, w - 12)
        self.text(x + w / 2, y + 12, t_name, font=f_nm, fill=IC_STROKE, anchor="mt", translate=False)
        self._line(x + 6, y + 32, x + w - 6, y + 32, color=(226, 200, 180), width=1.0)

        anchors: dict[str, tuple[float, float]] = {}
        lp = left_pins or []
        rp = right_pins or []
        top_pad = 48
        usable = h - top_pad - 16
        max_pin_w = (w / 2 - 10) if (lp and rp) else (w - 14)

        if lp:
            step = usable / max(1, len(lp) - 1) if len(lp) > 1 else 0
            for i, p in enumerate(lp):
                py = y + top_pad + (i * step if len(lp) > 1 else usable / 2)
                self.wire(x - 16, py, x, py, color=INK, width=2.0)
                tp = self._tr(p)
                fp = self._fit_font(tp, F_MONO_B, 10.5, 7.8, max_pin_w)
                self.text(x + 6, py, tp, font=fp, fill=INK, anchor="lm", translate=False)
                anchors[f"L:{p}"] = (x - 16, py)

        if rp:
            step = usable / max(1, len(rp) - 1) if len(rp) > 1 else 0
            for i, p in enumerate(rp):
                py = y + top_pad + (i * step if len(rp) > 1 else usable / 2)
                self.wire(x + w, py, x + w + 16, py, color=INK, width=2.0)
                tp = self._tr(p)
                fp = self._fit_font(tp, F_MONO_B, 10.5, 7.8, max_pin_w)
                self.text(x + w - 6, py, tp, font=fp, fill=INK, anchor="rm", translate=False)
                anchors[f"R:{p}"] = (x + w + 16, py)

        return anchors

    def save_png(self, path: str) -> None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        final = self.img.resize((self.W, self.H), Image.Resampling.LANCZOS)
        final.save(path, "PNG", optimize=True)

    def save_svg(self, path: str) -> None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        content = "\n".join(self.svg) + "\n</svg>\n"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)

    def save(self, png_path: str, svg_path: str | None = None) -> None:
        self.save_png(png_path)
        if svg_path:
            self.save_svg(svg_path)


# ============================================================================
# Helper for standard 2-block / 3-block sensor schematics + bespoke circuits
# ============================================================================
def draw_standard_uno_module(
    png_path: str,
    sheet: str,
    title: str,
    sub: str,
    u2_ref: str,
    u2_name: str,
    conns: list[tuple[str, str, str]],  # (uno_pin, mod_pin, style: "pwr"|"gnd"|"sig"|"r220"|"r1k")
    extra_fn=None,
    notes: list[str] | None = None,
    mcu_name: str = "ARDUINO UNO R3",
    voltage: str = "5 V Logic",
    lang: str | None = None,
    svg_path: str | None = None,
) -> None:
    c = SchemCanvas(title, sub, sheet, voltage=voltage, lang=lang)
    uno_pins = [u for u, _, _ in conns]
    mod_pins = [m for _, m, _ in conns]
    u1_h = max(210, 62 + len(uno_pins) * 34)
    u1 = c.ic_block(70, 90, 175, u1_h, "U1", mcu_name, right_pins=uno_pins)
    u2 = c.ic_block(455, 90, 200, u1_h, u2_ref, u2_name, left_pins=mod_pins, right_pins=["OUT"] if extra_fn == "led_out" else None)

    for i, (up, mp, st) in enumerate(conns):
        x1, y1 = u1[f"R:{up}"]
        x2, y2 = u2[f"L:{mp}"]
        if st == "pwr":
            c.wire(x1, y1, x2, y2, color=WIRE_PWR)
            mx = (x1 + x2) / 2
            c.dot(mx, y1, WIRE_PWR)
            c.vcc(mx, y1, "+3.3V" if "3.3" in up else "+5V")
        elif st == "gnd":
            c.wire(x1, y1, x2, y2, color=WIRE_GND)
            mx = (x1 + x2) / 2
            c.dot(mx, y1, WIRE_GND)
            c.gnd(mx, y1)
        elif st == "r220":
            c.resistor_h(x1, x2, y1, ref=f"R{i+1}", val="220 Ω")
        elif st == "r1k":
            c.resistor_h(x1, x2, y1, ref=f"R{i+1}", val="1 kΩ")
        else:
            c.wire(x1, y1, x2, y2, color=WIRE_SIG)

    if callable(extra_fn):
        extra_fn(c, u1, u2)

    if notes:
        c.note_box(40, 442, 502, 118, notes)
    c.save(png_path, svg_path)


# ============================================================================
# 30 Component Lesson Electrical Schematics (EN + PL, SVG + PNG)
# ============================================================================
def build_component_schematics(lang: str = "en") -> None:
    global CURRENT_LANG
    CURRENT_LANG = lang
    COMP_OUT = COMP_PNG_EN if lang == "en" else COMP_PNG_PL
    os.makedirs(COMP_OUT, exist_ok=True)

    # 01 - Breadboard, LED & 220 Ohm resistor
    c = SchemCanvas("01 — LED Current-Limiting Circuit", "5V -> R1 (220 Ohm) -> D1 (5mm LED) -> GND", "C-01")
    u1 = c.ic_block(80, 130, 175, 190, "U1", "ARDUINO UNO R3", right_pins=["5V", "GND"])
    x1, y1 = u1["R:5V"]
    xg, yg = u1["R:GND"]
    c.vcc(x1 + 35, y1, "+5V")
    c.dot(x1 + 35, y1, WIRE_PWR)
    c.wire(x1, y1, x1 + 60, y1, WIRE_PWR)
    c.resistor_h(x1 + 60, x1 + 210, y1, "R1", "220 Ω (1/4W)")
    c.wire(x1 + 210, y1, x1 + 290, y1, WIRE_SIG)
    c.led_v(x1 + 290, y1, yg, "D1", "LED 5mm (Vf≈2V)")
    c.wire(xg, yg, x1 + 290, yg, WIRE_GND)
    c.dot(x1 + 145, yg, WIRE_GND)
    c.gnd(x1 + 145, yg)
    c.note_box(40, 410, 520, 145, [
        "Ohm's Law: I_LED = (5.0V - 2.0V) / 220 Ω = 13.6 mA (safe for LED & Uno).",
        "Long leg = Anode (+), flat side / short leg = Cathode (-).",
        "Never wire an LED directly across 5V and GND without R1!",
    ], "CIRCUIT EQUATION")
    c.save(os.path.join(COMP_OUT, "01-breadboard-led-resistor.png"))

    # 02 - Digital output blink (D8 -> 220 Ohm -> LED -> GND)
    c = SchemCanvas("02 — Digital Output LED Driver", "Uno D8 (OUTPUT) -> R1 220 Ohm -> D1 -> GND", "C-02")
    u1 = c.ic_block(80, 130, 175, 200, "U1", "ARDUINO UNO R3", right_pins=["D8", "D13 (LED_BUILTIN)", "GND"])
    x8, y8 = u1["R:D8"]
    xg, yg = u1["R:GND"]
    c.resistor_h(x8, x8 + 180, y8, "R1", "220 Ω")
    c.wire(x8 + 180, y8, x8 + 260, y8, WIRE_SIG)
    c.led_v(x8 + 260, y8, yg, "D1", "External LED")
    c.wire(xg, yg, x8 + 260, yg, WIRE_GND)
    c.gnd(x8 + 130, yg)
    c.dot(x8 + 130, yg, WIRE_GND)
    c.net_flag(u1["R:D13 (LED_BUILTIN)"][0], u1["R:D13 (LED_BUILTIN)"][1], "Onboard L LED", color=WIRE_SIG)
    c.note_box(40, 415, 520, 140, [
        "HIGH = 5.0V -> current flows D8 -> R1 -> D1 -> GND (LED ON).",
        "LOW  = 0.0V -> 0 mA current (LED OFF). Safe pin limit: <= 20 mA.",
        "Use millis() instead of delay() for non-blocking multi-tasking.",
    ])
    c.save(os.path.join(COMP_OUT, "02-digital-output-blink.png"))

    # 03 - Button + INPUT_PULLUP
    c = SchemCanvas("03 — Pushbutton with Internal Pull-Up", "D2 (INPUT_PULLUP) -> SW1 -> GND | D8 -> LED", "C-03")
    u1 = c.ic_block(70, 110, 195, 240, "U1", "ARDUINO UNO R3", right_pins=["D2 (INPUT_PULLUP)", "D8 (OUTPUT)", "GND"])
    x2, y2 = u1["R:D2 (INPUT_PULLUP)"]
    x8, y8 = u1["R:D8 (OUTPUT)"]
    xg, yg = u1["R:GND"]
    # Draw dotted internal pull-up explanation outside pin
    c.vcc(x2 + 60, y2 - 55, "+5V (internal)")
    c.resistor_v(x2 + 60, y2 - 55, y2, "R_PU", "~35 kΩ (int)")
    c.dot(x2 + 60, y2, WIRE_SIG)
    c.wire(x2, y2, x2 + 160, y2, WIRE_SIG)
    c.switch_v(x2 + 160, y2, yg, "SW1", "Tactile / Key")
    c.resistor_h(x8, x8 + 260, y8, "R1", "220 Ω")
    c.wire(x8 + 260, y8, x8 + 310, y8, WIRE_SIG)
    c.led_v(x8 + 310, y8, yg, "D1", "Status LED")
    c.wire(xg, yg, x8 + 310, yg, WIRE_GND)
    c.dot(x2 + 160, yg, WIRE_GND)
    c.gnd(x2 + 80, yg)
    c.dot(x2 + 80, yg, WIRE_GND)
    c.note_box(40, 420, 520, 135, [
        "Idle (SW1 open): R_PU holds D2 at +5V -> digitalRead(2) == HIGH.",
        "Pressed (SW1 closed): D2 shorts safely to GND -> digitalRead(2) == LOW.",
        "Always debounce mechanical switch bounce (~25-50 ms) in software.",
    ])
    c.save(os.path.join(COMP_OUT, "03-button-input-pullup.png"))

    # 04 - Power boards & MP1584 buck converter
    c = SchemCanvas("04 — External Power & MP1584 Buck Topology", "Battery (7-12V) -> MP1584 Buck -> Regulated 5.0V Rail", "C-04")
    b1 = c.ic_block(60, 120, 160, 180, "BT1", "BATTERY PACK", right_pins=["V_BAT (+7..12V)", "GND (-)"])
    u2 = c.ic_block(340, 120, 195, 180, "U1", "MP1584EN BUCK", left_pins=["IN+", "IN-"], right_pins=["OUT+ (5.0V)", "OUT- (GND)"])
    u3 = c.ic_block(680, 100, 210, 230, "LOAD", "UNO / 5V RAIL", left_pins=["5V Rail", "GND (Shared)"])
    c.wire(b1["R:V_BAT (+7..12V)"][0], b1["R:V_BAT (+7..12V)"][1], u2["L:IN+"][0], u2["L:IN+"][1], WIRE_PWR)
    c.wire(b1["R:GND (-)"][0], b1["R:GND (-)"][1], u2["L:IN-"][0], u2["L:IN-"][1], WIRE_GND)
    c.wire(u2["R:OUT+ (5.0V)"][0], u2["R:OUT+ (5.0V)"][1], u3["L:5V Rail"][0], u3["L:5V Rail"][1], WIRE_PWR)
    c.wire(u2["R:OUT- (GND)"][0], u2["R:OUT- (GND)"][1], u3["L:GND (Shared)"][0], u3["L:GND (Shared)"][1], WIRE_GND)
    c.vcc(605, u2["R:OUT+ (5.0V)"][1], "5.00V (Tune first!)")
    c.dot(605, u2["R:OUT+ (5.0V)"][1], WIRE_PWR)
    c.gnd(605, u2["R:OUT- (GND)"][1], "Common GND")
    c.dot(605, u2["R:OUT- (GND)"][1], WIRE_GND)
    c.note_box(40, 415, 520, 140, [
        "CRITICAL: Measure MP1584 OUT+ with a multimeter BEFORE connecting Uno/ESP32!",
        "MB102 breadboard-power jumpers select 3.3V or 5V per rail independently.",
        "Always tie ALL power grounds together so logic signals share 0V reference.",
    ])
    c.save(os.path.join(COMP_OUT, "04-power-boards-and-buck.png"))

    # 05 - Potentiometer voltage divider + PWM LED
    c = SchemCanvas("05 — Potentiometer Divider & PWM Dimmer", "5V -> RV1 10k Pot -> A0 (0-1023) | D9 ~PWM -> LED", "C-05")
    u1 = c.ic_block(70, 110, 175, 240, "U1", "ARDUINO UNO R3", right_pins=["5V", "A0 (ADC)", "D9 (~PWM)", "GND"])
    x5, y5 = u1["R:5V"]
    xa, ya = u1["R:A0 (ADC)"]
    x9, y9 = u1["R:D9 (~PWM)"]
    xg, yg = u1["R:GND"]
    px = 420
    c.vcc(px, 125, "+5V")
    c.wire(x5, y5, px, y5, WIRE_PWR)
    c.wire(px, y5, px, 125, WIRE_PWR)
    wx, wy = c.pot_v(px, 125, 290, "RV1", "10 kΩ Linear", wiper_dir="left")
    c.polywire([(xa, ya), (340, ya), (340, wy), (wx, wy)], WIRE_SIG)
    c.wire(px, 290, px, yg, WIRE_GND)
    c.wire(xg, yg, 740, yg, WIRE_GND)
    c.dot(px, yg, WIRE_GND)
    c.gnd(px, yg)
    # PWM LED on right
    c.polywire([(x9, y9), (530, y9)], WIRE_SIG)
    c.resistor_h(530, 660, y9, "R1", "220 Ω")
    c.wire(660, y9, 740, y9, WIRE_SIG)
    c.led_v(740, y9, yg, "D1", "PWM LED")
    c.note_box(40, 420, 520, 135, [
        "Wiper voltage: V_A0 = 5.0V * (R_bottom / 10kΩ) -> analogRead(A0) = 0..1023.",
        "Divide by 4 (or map) to feed analogWrite(D9, 0..255) for smooth dimming.",
    ])
    c.save(os.path.join(COMP_OUT, "05-potentiometer-analog-input.png"))

    # 06 - NPN S8050 Low-Side Transistor DC Motor Driver + Flyback Diode!
    c = SchemCanvas("06 — NPN S8050 Low-Side DC Motor Driver", "D9 -> R1 1k -> Q1 Base | M1 + Flyback Diode -> +5V", "C-06")
    u1 = c.ic_block(60, 150, 175, 220, "U1", "ARDUINO UNO R3", right_pins=["D9 (~PWM)", "GND"])
    x9, y9 = u1["R:D9 (~PWM)"]
    xg, yg = u1["R:GND"]
    q_y = 290
    c.resistor_h(x9, 415, y9, "R1", "1 kΩ Base")
    q = c.npn_bjt(490, q_y, "Q1", "S8050 NPN")
    c.polywire([(415, y9), (435, y9), (435, q_y), q["B"]], WIRE_SIG)
    # Collector -> Motor -> +5V External (plenty of vertical clearance!)
    cx = q["C"][0]
    m = c.motor(cx, 170, "M1", "DC Motor 130")
    c.wire(cx, q["C"][1], m["bot"][0], m["bot"][1], INK)
    c.vcc(cx, 95, "+5V Ext")
    c.wire(cx, 95, m["top"][0], m["top"][1], WIRE_PWR)
    # Parallel Flyback Diode across M1!
    c.dot(cx, 118, WIRE_PWR)
    c.dot(cx, 225, INK)
    c.wire(cx, 118, cx + 145, 118, WIRE_PWR)
    c.diode_up(cx + 145, 118, 225, "D1", "Flyback (1N4007)")
    c.wire(cx + 145, 225, cx, 225, INK)
    # Emitter -> GND
    c.wire(q["E"][0], q["E"][1], q["E"][0], yg, WIRE_GND)
    c.wire(xg, yg, q["E"][0], yg, WIRE_GND)
    c.dot(q["E"][0], yg, WIRE_GND)
    c.gnd(q["E"][0], yg, "Common GND")
    c.note_box(40, 420, 502, 135, [
        "Base current: I_B = (5V - 0.7V) / 1 kΩ = 4.3 mA (safe for Uno D9!).",
        "Q1 (S8050) switches up to ~500 mA motor current cleanly to GND.",
        "Flyback diode D1 absorbs inductive voltage spikes when M1 turns OFF.",
    ])
    c.save(os.path.join(COMP_OUT, "06-transistors-and-dc-motors.png"))

    # 07 - XY Joystick
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "07-joystick-xy-and-ps2-pad.png"), "C-07",
        "07 — 2-Axis XY Joystick Schematic", "Dual 10k Pots (VRx->A0, VRy->A1) + SW (D2)",
        "J1", "JOYSTICK XY / PS2",
        [("5V", "+5V", "pwr"), ("A0", "VRx (X-pot)", "sig"), ("A1", "VRy (Y-pot)", "sig"),
         ("D2 (PULLUP)", "SW (Button)", "sig"), ("GND", "GND", "gnd")],
        notes=[
            "VRx & VRy are two orthogonal 10 kΩ potentiometers centered near ~512.",
            "SW shorts to GND when pressed -> enable pinMode(2, INPUT_PULLUP).",
            "Add a software deadzone (~480..544) around center for clean idle stop.",
        ],
    )

    # 08 - Rotary Encoder
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "08-rotary-encoder.png"), "C-08",
        "08 — KY-040 Quadrature Rotary Encoder", "CLK (D2 INT0) & DT (D3) 90° Phase + SW (D4)",
        "ENC1", "KY-040 ENCODER",
        [("5V", "+", "pwr"), ("D2 (INT0)", "CLK (A)", "sig"), ("D3 (INT1)", "DT (B)", "sig"),
         ("D4 (PULLUP)", "SW", "sig"), ("GND", "GND", "gnd")],
        notes=[
            "CLK and DT output 90°-shifted Gray-code pulses (CW vs CCW detection).",
            "Onboard 10 kΩ pull-ups pull CLK/DT to +5V; SW uses INPUT_PULLUP.",
            "Attach FALLING interrupt on D2 and read D3 to track direction cleanly.",
        ],
    )

    # 09 - 4x4 Matrix Keypad
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "09-keypad-4x4.png"), "C-09",
        "09 — 4×4 Matrix Membrane Keypad", "4 Row Outputs (D9..D6) × 4 Col Inputs (D5..D2)",
        "KP1", "4x4 MATRIX KEYPAD",
        [("D9..D6", "R1..R4 (Rows)", "sig"), ("D5..D2", "C1..C4 (Cols)", "sig")],
        notes=[
            "16 passive switches arranged in 4 rows × 4 columns (zero VCC/GND needed!).",
            "Keypad library drives one Row LOW at a time and scans Columns (INPUT_PULLUP).",
            "Pin 1 (leftmost ribbon pin facing front) = Row 1; Pin 8 = Col 4.",
        ],
    )

    # 10 - Motion/Tilt/Vibration/Knock/Impact Switches
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "10-motion-shock-tilt-switches.png"), "C-10",
        "10 — Tilt, Vibration, Knock & Impact Switches", "Digital Contact Switch on D2 -> Alert LED D8",
        "SW_MOD", "TILT / VIBR / IMPACT",
        [("5V", "VCC (+)", "pwr"), ("D2 (PULLUP)", "S / DO", "sig"), ("GND", "GND (-)", "gnd")],
        extra_fn=lambda c, u1, u2: (
            c.wire(700, 150, 790, 150, WIRE_SIG),
            c.text(700, 138, "Uno D8 ->", font=c.f_pin, fill=WIRE_SIG, anchor="lb"),
            c.resistor_h(745, 855, 150, "R1", "220 Ω"),
            c.led_v(875, 150, 260, "D1", "Trigger LED"),
            c.wire(855, 150, 875, 150, WIRE_SIG),
            c.gnd(875, 260),
        ),
        notes=[
            "Passive spring/ball switches close momentarily (<10 ms) on tilt or impact.",
            "Keep loop() non-blocking (no long delay()) so brief knock pulses aren't missed.",
            "impact-sensor micro-switch has COM/NO contacts pre-pulled on its 3-pin PCB.",
        ],
    )

    # 11 - Magnetic Reed & Hall Sensors
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "11-magnetic-hall-and-reed-sensors.png"), "C-11",
        "11 — Magnetic Reed & Hall Effect Sensors", "Digital DO (D2) + Linear Analog AO (A0)",
        "U2", "HALL / REED MODULE",
        [("5V", "VCC (+)", "pwr"), ("A0 (ADC)", "AO (Linear)", "sig"), ("D2 (IN)", "DO (LM393)", "sig"), ("GND", "GND (-)", "gnd")],
        notes=[
            "Reed switches close mechanically in any magnetic pole; Hall detects South/North.",
            "Linear Hall (KY-024): idle AO ≈ 512 (~2.5V), rises/drops with magnet pole.",
            "Tune the blue LM393 trimpot to adjust the digital DO switching distance.",
        ],
    )

    # 12 - Touch & Optical IR Sensors
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "12-touch-and-optical-ir-sensors.png"), "C-12",
        "12 — Metal Touch & Optical IR Sensors", "TCRT5000 / FC-51 / KY-010 / KY-036 -> D2 & A0",
        "U2", "OPTICAL / TOUCH",
        [("5V", "VCC", "pwr"), ("D2 (IN)", "DO / OUT", "sig"), ("A0 (ADC)", "AO (Opt)", "sig"), ("GND", "GND", "gnd")],
        notes=[
            "FC-51 obstacle-ir: DO goes LOW when IR reflects off an object (2-30 cm).",
            "TCRT5000 line-tracker: white reflects IR (LOW), black tape absorbs IR (HIGH).",
            "KY-010 optical-break: slot clear -> LOW, slot blocked by encoder disc -> HIGH.",
        ],
    )

    # 13 - RGB & Dual-Color LEDs (3 separate 220 Ohm resistors!)
    c = SchemCanvas("13 — RGB Common-Cathode PWM Driver", "D9/D10/D11 -> 3x Separate 220 Ohm -> RGB -> GND", "C-13")
    u1 = c.ic_block(60, 100, 175, 260, "U1", "ARDUINO UNO R3", right_pins=["D9 (~PWM R)", "D10 (~PWM G)", "D11 (~PWM B)", "GND"])
    xr, yr = u1["R:D9 (~PWM R)"]
    xg, yg = u1["R:D10 (~PWM G)"]
    xb, yb = u1["R:D11 (~PWM B)"]
    x0, y0 = u1["R:GND"]
    for ref, lbl, py, col in [("R1", "Red", yr, (220, 38, 38)), ("R2", "Grn", yg, (22, 163, 74)), ("R3", "Blu", yb, (37, 99, 235))]:
        c.resistor_h(xr, 455, py, ref, "220 Ω")
        c.led_h(455, 650, py, f"D_{lbl}", lbl, color=col)
        c.wire(650, py, 720, py, WIRE_GND)
        c.dot(720, py, WIRE_GND)
    c.wire(720, yr, 720, y0, WIRE_GND)
    c.wire(x0, y0, 720, y0, WIRE_GND)
    c.gnd(720, y0, "Common Cathode (-)")
    c.note_box(40, 420, 520, 135, [
        "ALWAYS use 3 separate 220 Ω resistors (Vf_Red≈2.0V vs Vf_Blue/Green≈3.1V)!",
        "Common Cathode: common leg -> GND, analogWrite(255) = full bright.",
        "Common Anode PCB: common -> +5V, invert PWM: analogWrite(255 - val).",
    ])
    c.save(os.path.join(COMP_OUT, "13-rgb-and-dual-color-leds.png"))

    # 14 - Buzzers Active & Passive + Pushbutton
    c = SchemCanvas("14 — Active / Passive Buzzer & Trigger Button", "D8 -> BZ1 (DC or tone()) | D2 (PULLUP) -> SW1 -> GND", "C-14")
    u1 = c.ic_block(65, 110, 185, 230, "U1", "ARDUINO UNO R3", right_pins=["D8 (OUT / tone)", "D2 (PULLUP)", "GND"])
    x8, y8 = u1["R:D8 (OUT / tone)"]
    x2, y2 = u1["R:D2 (PULLUP)"]
    xg, yg = u1["R:GND"]
    bz = c.buzzer(480, y8 + 10, "BZ1", "Active / Passive")
    c.polywire([(x8, y8), (540, y8), (540, bz["p1"][1]), bz["p1"]], WIRE_SIG)
    c.polywire([bz["p2"], (540, bz["p2"][1]), (540, yg)], WIRE_GND)
    c.dot(540, yg, WIRE_GND)
    c.wire(x2, y2, 680, y2, WIRE_SIG)
    c.switch_v(680, y2, yg, "SW1", "Play Trigger")
    c.wire(xg, yg, 680, yg, WIRE_GND)
    c.gnd(400, yg)
    c.dot(400, yg, WIRE_GND)
    c.note_box(40, 420, 520, 135, [
        "Active buzzer: built-in oscillator -> digitalWrite(D8, HIGH) beeps ~2.3 kHz.",
        "Passive buzzer: needs square wave -> tone(D8, freqHz, ms) (uses Timer2).",
        "Note: tone() disables PWM on Uno pins D3 and D11 while sounding.",
    ])
    c.save(os.path.join(COMP_OUT, "14-buzzers-active-and-passive.png"))

    # 15 - 1-Channel Relay with Isolated COM/NO/NC Load Loop!
    c = SchemCanvas("15 — 1-Channel Opto-Isolated Relay Circuit", "D7 (Active-LOW) -> Coil | Isolated COM-NO 5V LED Load", "C-15")
    u1 = c.ic_block(55, 100, 170, 250, "U1", "ARDUINO UNO R3", right_pins=["5V", "D7 (IN)", "D2 (BTN)", "GND"])
    k1 = c.ic_block(330, 100, 210, 220, "K1", "5V RELAY MODULE", left_pins=["VCC", "IN (Active-LOW)", "GND"], right_pins=["COM", "NO (Norm Open)", "NC (Norm Closed)"])
    c.wire(u1["R:5V"][0], u1["R:5V"][1], k1["L:VCC"][0], k1["L:VCC"][1], WIRE_PWR)
    c.wire(u1["R:D7 (IN)"][0], u1["R:D7 (IN)"][1], k1["L:IN (Active-LOW)"][0], k1["L:IN (Active-LOW)"][1], WIRE_SIG)
    c.polywire([u1["R:GND"], (280, u1["R:GND"][1]), (280, k1["L:GND"][1]), k1["L:GND"]], WIRE_GND)
    c.gnd(280, u1["R:GND"][1])
    c.dot(280, u1["R:GND"][1], WIRE_GND)
    # Button on D2
    c.polywire([u1["R:D2 (BTN)"], (255, u1["R:D2 (BTN)"][1])], WIRE_SIG)
    c.net_flag(255, u1["R:D2 (BTN)"][1], "SW1->GND", side="right")
    # Isolated Load Loop on right (COM -> +5V_LOAD, NO -> 220R -> LED -> GND_LOAD)
    xc, yc = k1["R:COM"]
    xno, yno = k1["R:NO (Norm Open)"]
    c.wire(xc, yc, 640, yc, WIRE_PWR)
    c.vcc(640, yc, "+5V Safe Load")
    c.resistor_h(xno, 730, yno, "R1", "220 Ω")
    c.wire(730, yno, 780, yno, WIRE_SIG)
    c.led_v(780, yno, 340, "D1", "Demo Load")
    c.gnd(780, 340, "Load GND")
    c.note_box(40, 420, 520, 135, [
        "Set digitalWrite(D7, HIGH) BEFORE pinMode(D7, OUTPUT) to prevent boot click!",
        "COM-NO is a dry isolated switch (~10 ms switch time) — NEVER use analogWrite()!",
        "SAFETY: Practice ONLY with safe 5-12V DC loads — NEVER open 230V AC mains!",
    ])
    c.save(os.path.join(COMP_OUT, "15-relay-1ch-switching.png"))

    # 16 - 74HC595 DIP-16 Full Pin Schematic
    c = SchemCanvas("16 — 74HC595 8-Bit Shift Register (DIP-16)", "3 Uno Pins (DS/SHCP/STCP) -> 8x LEDs via 220 Ohm", "C-16")
    u1 = c.ic_block(55, 100, 160, 260, "U1", "ARDUINO UNO R3", right_pins=["D11 (Data)", "D12 (Clock)", "D8 (Latch)", "5V", "GND"])
    u2 = c.ic_block(330, 80, 225, 310, "U2", "74HC595 (DIP-16)",
                    left_pins=["14:DS (SER)", "11:SHCP", "12:STCP", "16:VCC / 10:MR", "8:GND / 13:OE"],
                    right_pins=["15:Q0", "1:Q1", "2..7:Q2..Q7", "9:Q7' (Chain)"])
    for idx, (up, mp, col) in enumerate([
        ("D11 (Data)", "14:DS (SER)", WIRE_SIG),
        ("D12 (Clock)", "11:SHCP", WIRE_SIG),
        ("D8 (Latch)", "12:STCP", WIRE_SIG),
        ("5V", "16:VCC / 10:MR", WIRE_PWR),
        ("GND", "8:GND / 13:OE", WIRE_GND),
    ]):
        mx = 248 + idx * 14
        c.polywire([u1[f"R:{up}"], (mx, u1[f"R:{up}"][1]), (mx, u2[f"L:{mp}"][1]), u2[f"L:{mp}"]], col)
    # Q0..Q7 -> 220R -> LEDs -> GND
    for idx, qp in enumerate(["15:Q0", "1:Q1", "2..7:Q2..Q7"]):
        qx, qy = u2[f"R:{qp}"]
        c.resistor_h(qx, 725, qy, f"R{idx+1}", "220 Ω")
        c.led_h(725, 865, qy, f"LED{idx}", "5mm")
        c.wire(865, qy, 905, qy, WIRE_GND)
        c.dot(905, qy, WIRE_GND)
    c.wire(905, u2["R:15:Q0"][1], 905, 340, WIRE_GND)
    c.gnd(905, 340)
    c.net_flag(u2["R:9:Q7' (Chain)"][0], u2["R:9:Q7' (Chain)"][1], "Next 74HC595 DS", color=WIRE_SIG)
    c.note_box(40, 420, 520, 135, [
        "MANDATORY TIES: Pin 10 (MR/SRCLR) -> +5V, Pin 13 (OE) -> GND!",
        "Keep total IC VCC/GND current <= 70 mA (~8 mA/LED with 220-330 Ω).",
        "Sequence: STCP LOW -> shiftOut(D11, D12, MSBFIRST, byte) -> STCP HIGH.",
    ])
    c.save(os.path.join(COMP_OUT, "16-74hc595-shift-register.png"))

    # 17 - Laser & IR Remote
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "17-laser-and-ir-remote.png"), "C-17",
        "17 — 38 kHz IR Receiver & 650 nm Laser Module", "VS1838B RX (D2) + Laser (D9) + Opt IR TX (D3)",
        "U2", "IR RX + LASER",
        [("5V", "IR VCC (+)", "pwr"), ("D2 (INT0)", "IR OUT (38kHz)", "sig"), ("D9 (OUT)", "Laser S (650nm)", "sig"),
         ("D3 (PWM)", "IR TX S (Opt)", "sig"), ("GND", "GND (-)", "gnd")],
        notes=[
            "VS1838B demodulates 38 kHz NEC packets from ir-remote (use IRremote v4+).",
            "Always verify silkscreen pin order on ir-receiver before powering 5V!",
            "EYE SAFETY: Never look into 650 nm laser-module or aim at eyes/mirrors.",
        ],
    )

    # 18 - 7-Segment Displays
    c = SchemCanvas("18 — 1-Digit 7-Segment Display (Common Cathode)", "D2..D9 -> 8x 220 Ohm -> Segments a..g, DP -> COM GND", "C-18")
    u1 = c.ic_block(60, 100, 175, 260, "U1", "ARDUINO UNO R3", right_pins=["D2..D8 (a..g)", "D9 (DP dot)", "GND"])
    u2 = c.ic_block(485, 100, 210, 260, "DS1", "7-SEG (10-PIN CC)", left_pins=["a..g (7 segs)", "DP (Pin 5)", "COM (Pins 3,8)"])
    c.resistor_h(u1["R:D2..D8 (a..g)"][0], u2["L:a..g (7 segs)"][0], u1["R:D2..D8 (a..g)"][1], "R1..R7", "7× 220 Ω")
    c.resistor_h(u1["R:D9 (DP dot)"][0], u2["L:DP (Pin 5)"][0], u1["R:D9 (DP dot)"][1], "R8", "220 Ω")
    c.wire(u1["R:GND"][0], u1["R:GND"][1], u2["L:COM (Pins 3,8)"][0], u2["L:COM (Pins 3,8)"][1], WIRE_GND)
    c.gnd(360, u1["R:GND"][1])
    c.dot(360, u1["R:GND"][1], WIRE_GND)
    c.note_box(40, 420, 520, 135, [
        "Every segment (a..g, DP) MUST have its own 220 Ω resistor for uniform brightness.",
        "Common Cathode: COM -> GND, HIGH lights segment (Common Anode: COM -> 5V).",
        "4-digit bare displays multiplex DIG1..DIG4 (D10..D13); TM1637 uses CLK/DIO.",
    ])
    c.save(os.path.join(COMP_OUT, "18-seven-segment-displays.png"))

    # 19 - 8x8 Matrix MAX7219
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "19-led-matrix-8x8-max7219.png"), "C-19",
        "19 — MAX7219 8×8 LED Matrix (3-Wire SPI)", "D11 DIN, D10 CS, D13 CLK -> 64 Multiplexed LEDs",
        "U2", "MAX7219 8x8 (IN)",
        [("5V", "VCC", "pwr"), ("D11 (MOSI)", "DIN (Input!)", "sig"), ("D10 (SS)", "CS / LOAD", "sig"),
         ("D13 (SCK)", "CLK", "sig"), ("GND", "GND", "gnd")],
        notes=[
            "ALWAYS wire Arduino to the INPUT side (DIN), NEVER the daisy-chain DOUT side!",
            "Call lc.shutdown(0, false) at boot and keep setIntensity(0, 2..4) on USB 5V.",
            "Daisy-chain DOUT -> next DIN to drive multiple panels from the same 3 pins.",
        ],
    )

    # 20 - I2C Shared Bus: LCD 1602 (0x27) & OLED 128x32 (0x3C)
    c = SchemCanvas("20 — Shared I2C Bus: LCD 1602 & OLED 128×32", "A4 (SDA) & A5 (SCL) with 4.7k Pull-Ups -> 0x27 & 0x3C", "C-20")
    u1 = c.ic_block(55, 110, 165, 240, "U1", "ARDUINO UNO R3", right_pins=["5V", "3.3V", "A4 (SDA)", "A5 (SCL)", "GND"])
    u2 = c.ic_block(455, 90, 195, 155, "DS1", "LCD 1602 I2C (0x27)", left_pins=["VCC (5V)", "SDA", "SCL", "GND"])
    u3 = c.ic_block(725, 250, 210, 155, "DS2", "OLED 128x32 (0x3C)", left_pins=["VCC (3.3V*)", "SDA", "SCL", "GND"])
    # SDA & SCL shared bus rails
    xsda, ysda = u1["R:A4 (SDA)"]
    xscl, yscl = u1["R:A5 (SCL)"]
    c.polywire([(xsda, ysda), (350, ysda), (350, u2["L:SDA"][1]), u2["L:SDA"]], WIRE_SIG)
    c.polywire([(xscl, yscl), (375, yscl), (375, u2["L:SCL"][1]), u2["L:SCL"]], WIRE_SIG)
    # Branch to OLED
    c.dot(350, ysda, WIRE_SIG)
    c.dot(375, yscl, WIRE_SIG)
    c.polywire([(350, ysda), (350, u3["L:SDA"][1]), u3["L:SDA"]], WIRE_SIG)
    c.polywire([(375, yscl), (375, u3["L:SCL"][1]), u3["L:SCL"]], WIRE_SIG)
    # Power
    c.polywire([u1["R:5V"], (305, u1["R:5V"][1]), (305, u2["L:VCC (5V)"][1]), u2["L:VCC (5V)"]], WIRE_PWR)
    c.polywire([u1["R:3.3V"], (325, u1["R:3.3V"][1]), (325, u3["L:VCC (3.3V*)"][1]), u3["L:VCC (3.3V*)"]], (234, 88, 12))
    c.polywire([u1["R:GND"], (405, u1["R:GND"][1]), (405, u2["L:GND"][1]), u2["L:GND"]], WIRE_GND)
    c.dot(405, u1["R:GND"][1], WIRE_GND)
    c.polywire([(405, u1["R:GND"][1]), (405, u3["L:GND"][1]), u3["L:GND"]], WIRE_GND)
    c.gnd(405, u3["L:GND"][1])
    c.note_box(40, 425, 520, 130, [
        "Open-drain I2C bus allows multiple devices on A4/A5 with unique 7-bit hex IDs.",
        "LCD1602 blank/blocks -> adjust blue contrast trimpot on PCF8574 backpack!",
        "Run the I2C scanner in Lesson 20 to verify 0x27 vs 0x3F (LCD) and 0x3C (OLED).",
    ])
    c.save(os.path.join(COMP_OUT, "20-lcd1602-and-oled-i2c.png"))

    # 21 - LDR Voltage Divider + LM393 Sound/Flame + LED/Buzzer (ZERO wire crossings!)
    c = SchemCanvas("21 — LDR Voltage Divider & LM393 Threshold", "5V -> LDR1 -> A0 -> R1 10k -> GND | D8 LED + D2 DO", "C-21")
    u1 = c.ic_block(60, 100, 175, 260, "U1", "ARDUINO UNO R3", right_pins=["5V", "A0 (ADC)", "D2 (DO)", "D8 (LED)", "GND"])
    x5, y5 = u1["R:5V"]
    xa, ya = u1["R:A0 (ADC)"]
    x2, y2 = u1["R:D2 (DO)"]
    x8, y8 = u1["R:D8 (LED)"]
    xg, yg = u1["R:GND"]
    # LDR1 + R1 divider cleanly on the right (x=760)
    dx = 760
    c.vcc(dx, 95, "+5V")
    c.polywire([(x5, y5), (dx - 80, y5), (dx - 80, 95), (dx, 95)], WIRE_PWR)
    c.dot(dx, 95, WIRE_PWR)
    c.ldr_v(dx, 95, ya, "LDR1", "Photoresistor")
    c.dot(dx, ya, WIRE_SIG)
    c.wire(xa, ya, dx, ya, WIRE_SIG)
    c.resistor_v(dx, ya, yg, "R1", "10 kΩ Pull-down")
    c.wire(xg, yg, dx, yg, WIRE_GND)
    c.dot(dx, yg, WIRE_GND)
    c.gnd(dx, yg)
    # LM393 digital threshold net flag cleanly on D2 (no vertical wires nearby)
    c.wire(x2, y2, x2 + 22, y2, WIRE_SIG)
    c.net_flag(x2 + 22, y2, "LM393 DO (Sound/Flame)", color=WIRE_SIG)
    # Alert LED branch on D8 cleanly in middle (x=535) — zero crossings!
    c.resistor_h(x8, 465, y8, "R2", "220 Ω")
    c.wire(465, y8, 535, y8, WIRE_SIG)
    c.led_v(535, y8, yg, "D1", "Alert LED")
    c.dot(535, yg, WIRE_GND)
    c.note_box(40, 420, 502, 135, [
        "Divider formula: V_A0 = 5V * (10 kΩ / (R_LDR + 10 kΩ)) -> bright = high A0.",
        "For flame/sound boards, wire VCC/GND + AO->A0 + DO->D2 (tune blue trimpot).",
        "Poll sound-microphone without delay() so 5-20 ms clap spikes are caught!",
    ])
    c.save(os.path.join(COMP_OUT, "21-light-flame-and-sound-sensors.png"))

    # 22 - Temperature & Humidity (LM35 A0, DS18B20 D4 + 4.7k pull-up, DHT D2)
    c = SchemCanvas("22 — Thermal Sensors: LM35, DS18B20 & DHT", "LM35 (A0) | DS18B20 1-Wire (D4 + 4.7k Pull-Up) | DHT (D2)", "C-22")
    u1 = c.ic_block(55, 85, 170, 290, "U1", "ARDUINO UNO R3", right_pins=["5V", "A0 (LM35/NTC)", "D4 (1-Wire)", "D2 (DHT)", "GND"])
    u2 = c.ic_block(585, 80, 205, 140, "U2", "DS18B20 (1-WIRE)", left_pins=["VDD", "DQ", "GND"])
    u3 = c.ic_block(585, 248, 205, 130, "U3", "DHT11 / LM35", left_pins=["VCC", "DATA / VOUT", "GND"])
    # 5V rail to DS18B20 VDD + pull-up node at x=470 (well clear of LM35 tag!)
    y5_rail = u2["L:VDD"][1]
    c.polywire([u1["R:5V"], (320, u1["R:5V"][1]), (320, y5_rail), u2["L:VDD"]], WIRE_PWR)
    c.vcc(470, y5_rail, "+5V")
    c.dot(470, y5_rail, WIRE_PWR)
    # 4.7k Pull-up cleanly between VDD (y5_rail) and DQ
    ydq = u2["L:DQ"][1]
    c.resistor_v(470, y5_rail, ydq, "R_PU", "4.7 kΩ")
    c.dot(470, ydq, WIRE_SIG)
    c.polywire([u1["R:D4 (1-Wire)"], (470, u1["R:D4 (1-Wire)"][1]), (470, ydq), u2["L:DQ"]], WIRE_SIG)
    # LM35 A0 net flag (clear left of x=470)
    c.wire(u1["R:A0 (LM35/NTC)"][0], u1["R:A0 (LM35/NTC)"][1], u1["R:A0 (LM35/NTC)"][0] + 16, u1["R:A0 (LM35/NTC)"][1], WIRE_SIG)
    c.net_flag(u1["R:A0 (LM35/NTC)"][0] + 16, u1["R:A0 (LM35/NTC)"][1], "LM35 VOUT (10mV/°C)", color=WIRE_SIG)
    # DHT / LM35 power + signal
    c.vcc(540, u3["L:VCC"][1], "+5V")
    c.wire(540, u3["L:VCC"][1], u3["L:VCC"][0], u3["L:VCC"][1], WIRE_PWR)
    c.polywire([u1["R:D2 (DHT)"], (505, u1["R:D2 (DHT)"][1]), (505, u3["L:DATA / VOUT"][1]), u3["L:DATA / VOUT"]], WIRE_SIG)
    # Shared GND bus cleanly at x=530
    c.polywire([u1["R:GND"], (530, u1["R:GND"][1]), (530, u2["L:GND"][1]), u2["L:GND"]], WIRE_GND)
    c.dot(530, u3["L:GND"][1], WIRE_GND)
    c.wire(530, u3["L:GND"][1], u3["L:GND"][0], u3["L:GND"][1], WIRE_GND)
    c.dot(530, u1["R:GND"][1], WIRE_GND)
    c.gnd(530, u1["R:GND"][1])
    c.note_box(40, 420, 502, 135, [
        "Bare DS18B20 REQUIRES R_PU = 4.7 kΩ between DQ (D4) and +5V (open-drain bus).",
        "LM35 flat face toward you: Left=+5V, Middle=A0, Right=GND (never reverse!).",
        "DHT11/22 minimum polling interval is 2 seconds (faster calls return NaN).",
    ])
    c.save(os.path.join(COMP_OUT, "22-temperature-and-humidity-sensors.png"))

    # 23 - Water/Soil Power-Gating (D7) & PIR Motion (D2)
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "23-water-soil-and-pir-sensors.png"), "C-23",
        "23 — Power-Gated Water/Soil Probe & PIR Motion", "D7 Powers Probe Only 10ms/Read | PIR OUT -> D2",
        "U2", "PROBE + HC-SR501",
        [("D7 (PWR GATE)", "Probe VCC", "pwr"), ("A0 (ADC)", "Probe AO", "sig"), ("5V (Always ON)", "PIR VCC", "pwr"),
         ("D2 (IN)", "PIR OUT (3.3V)", "sig"), ("GND", "All GND", "gnd")],
        notes=[
            "ANTI-CORROSION: D7 energizes resistive water/soil probe ONLY 10 ms per read!",
            "HC-SR501 PIR requires 30-60 s warm-up after power-on; OUT is 3.3V HIGH.",
            "Keep top SMD components of water-sensor completely dry!",
        ],
    )

    # 24 - Ultrasonic HC-SR04 & Pulse Sensor
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "24-ultrasonic-hcsr04-and-pulse.png"), "C-24",
        "24 — HC-SR04 Sonar & Optical PPG Pulse Sensor", "D10 TRIG (10us), D11 ECHO (Timeout 30ms) + A0 PPG",
        "U2", "HC-SR04 + PULSE",
        [("5V", "VCC (Both)", "pwr"), ("D10 (OUT)", "HC-SR04 TRIG", "sig"), ("D11 (IN)", "HC-SR04 ECHO", "sig"),
         ("A0 (ADC)", "Pulse PPG S", "sig"), ("GND", "GND (Both)", "gnd")],
        notes=[
            "Distance formula: cm = pulseIn(D11, HIGH, 30000UL) / 58.2 (wait >= 60 ms).",
            "ECHO outputs 5V! Use a 1kΩ/2kΩ divider if wiring HC-SR04 to 3.3V ESP32.",
            "Rest fingertip lightly on pulse-sensor and open Serial Plotter for PPG wave.",
        ],
    )

    # 25 - RTC DS1302 / DS3231
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "25-rtc-clock-module.png"), "C-25",
        "25 — Real-Time Clock Module (DS1302 / DS3231)", "DS1302 3-Wire (D6/D7/D5) or DS3231 I2C (A4/A5)",
        "U2", "RTC (CR2032)",
        [("5V", "VCC", "pwr"), ("D6", "CLK (DS1302)", "sig"), ("D7", "DAT (DS1302)", "sig"),
         ("D5", "RST (DS1302)", "sig"), ("GND", "GND", "gnd")],
        notes=[
            "Inspect chip silkscreen: DS1302 uses 3 pins (CLK/DAT/RST); DS3231 uses I2C 0x68.",
            "Insert CR2032 coin battery with '+' side UP to keep time during power loss.",
            "Only write compile time once (guard with IsDateTimeValid() check).",
        ],
    )

    # 26 - MPU6050 6-Axis IMU
    draw_standard_uno_module(
        os.path.join(COMP_OUT, "26-gyro-mpu6050-i2c.png"), "C-26",
        "26 — 6-Axis IMU: MPU6050 (GY-521 I2C 0x68)", "A4 SDA / A5 SCL | AD0->GND (0x68) | D8 Tilt LED",
        "U2", "GY-521 MPU6050",
        [("5V (LDO)*", "VCC (Onboard LDO)", "pwr"), ("A4 (SDA)", "SDA", "sig"), ("A5 (SCL)", "SCL", "sig"),
         ("GND", "GND & AD0 (0x68)", "gnd")],
        notes=[
            "Wake MPU6050 in setup(): write 0x00 to register PWR_MGMT_1 (0x6B)!",
            "Verify onboard 3.3V LDO regulator on GY-521 before wiring VCC to 5V.",
            "Shares A4/A5 cleanly with LCD1602 (0x27) and OLED (0x3C) — zero conflict.",
        ],
    )

    # 27 - RFID RC522 (3.3V ONLY!) & SD Card Shared SPI Bus
    c = SchemCanvas("27 — Shared SPI Bus: RFID RC522 (3.3V!) & SD", "Shared SCK/MOSI/MISO + Separate CS (D10 & D4)", "C-27", voltage="3.3 V RC522!")
    u1 = c.ic_block(55, 85, 175, 315, "U1", "ARDUINO UNO R3", right_pins=["3.3V (RC522!)", "D13 (SCK)", "D11 (MOSI)", "D12 (MISO)", "D10 (RC522 CS)", "D9 (RST)", "D4 (SD CS)", "GND"])
    u2 = c.ic_block(455, 85, 200, 205, "U2", "RFID-RC522 (3.3V!)", left_pins=["3.3V ONLY", "SCK", "MOSI", "MISO", "SDA (CS)", "RST", "GND"])
    u3 = c.ic_block(745, 225, 195, 175, "U3", "SD CARD (SPI)", left_pins=["VCC (LDO)", "SCK/MOSI/MISO", "CS (D4)", "GND"])
    # Power 3.3V strictly to RC522
    c.wire(u1["R:3.3V (RC522!)"][0], u1["R:3.3V (RC522!)"][1], u2["L:3.3V ONLY"][0], u2["L:3.3V ONLY"][1], (234, 88, 12), 2.8)
    c.vcc(345, u1["R:3.3V (RC522!)"][1], "+3.3V ONLY!")
    c.dot(345, u1["R:3.3V (RC522!)"][1], (234, 88, 12))
    # Shared SPI lines — each staggered onto its own vertical lane so none touch!
    for idx, (up, mp) in enumerate([("D13 (SCK)", "SCK"), ("D11 (MOSI)", "MOSI"), ("D12 (MISO)", "MISO"), ("D10 (RC522 CS)", "SDA (CS)"), ("D9 (RST)", "RST")]):
        mx = 320 + idx * 18
        c.polywire([u1[f"R:{up}"], (mx, u1[f"R:{up}"][1]), (mx, u2[f"L:{mp}"][1]), u2[f"L:{mp}"]], WIRE_SIG)
    # SD VCC + CS + shared bus flag
    c.vcc(705, u3["L:VCC (LDO)"][1], "+5V")
    c.wire(705, u3["L:VCC (LDO)"][1], u3["L:VCC (LDO)"][0], u3["L:VCC (LDO)"][1], WIRE_PWR)
    c.polywire([u1["R:D4 (SD CS)"], (690, u1["R:D4 (SD CS)"][1]), (690, u3["L:CS (D4)"][1]), u3["L:CS (D4)"]], (124, 58, 237))
    c.net_flag(u3["L:SCK/MOSI/MISO"][0], u3["L:SCK/MOSI/MISO"][1], "Shared D13/11/12", side="left", color=WIRE_SIG)
    c.polywire([u1["R:GND"], (422, u1["R:GND"][1]), (422, u2["L:GND"][1]), u2["L:GND"]], WIRE_GND)
    c.dot(422, u1["R:GND"][1], WIRE_GND)
    c.wire(422, u1["R:GND"][1], u3["L:GND"][0], u3["L:GND"][1], WIRE_GND)
    c.gnd(422, u1["R:GND"][1])
    c.note_box(40, 425, 502, 130, [
        "CRITICAL: NEVER connect rfid-rc522 VCC to 5V — 5V destroys MFRC522 instantly!",
        "RC522 pin printed 'SDA' is SPI Chip Select (D10), NOT I2C A4.",
        "Keep only ONE SPI device's CS LOW at a time (D10 for RC522, D4 for SD).",
    ])
    c.save(os.path.join(COMP_OUT, "27-rfid-rc522-and-sd-card-spi.png"))

    # 28 - Servo SG90 & Stepper 28BYJ-48 + ULN2003
    c = SchemCanvas("28 — SG90 Servo & 28BYJ-48 Stepper (ULN2003)", "D9 Servo (Timer1) + D4..D7 ULN2003 + External 5V Rail", "C-28")
    u1 = c.ic_block(55, 90, 165, 290, "U1", "ARDUINO UNO R3", right_pins=["D9 (Servo PWM)", "D4 (IN1)", "D5 (IN2)", "D6 (IN3)", "D7 (IN4)", "GND"])
    u2 = c.ic_block(415, 90, 200, 115, "M1", "SG90 MICRO SERVO", left_pins=["Orange (SIG)", "Red (+5V Ext)", "Brown (GND)"])
    u3 = c.ic_block(415, 225, 200, 170, "U2", "ULN2003 DRIVER", left_pins=["IN1..IN4 (4x)", "+5V Ext", "GND"], right_pins=["5-Pin JST"])
    # Strictly horizontal D9 -> SG90 Orange
    c.wire(u1["R:D9 (Servo PWM)"][0], u1["R:D9 (Servo PWM)"][1], u2["L:Orange (SIG)"][0], u2["L:Orange (SIG)"][1], WIRE_SIG)
    # 4-wire stepper bus from D4..D7 neatly bundled into IN1..IN4
    for dp in ("D4 (IN1)", "D5 (IN2)", "D6 (IN3)", "D7 (IN4)"):
        c.wire(u1[f"R:{dp}"][0], u1[f"R:{dp}"][1], 290, u1[f"R:{dp}"][1], WIRE_SIG)
    c.wire(290, u1["R:D4 (IN1)"][1], 290, u1["R:D7 (IN4)"][1], WIRE_SIG, 3.2)
    c.polywire([(290, u1["R:D5 (IN2)"][1]), (325, u1["R:D5 (IN2)"][1]), (325, u3["L:IN1..IN4 (4x)"][1]), u3["L:IN1..IN4 (4x)"]], WIRE_SIG, 2.8)
    c.text(284, u1["R:D4 (IN1)"][1] - 10, "4-Wire Bus", font=c.f_sm, fill=WIRE_SIG, anchor="rm")
    # Motor aligned horizontally with 5-Pin JST!
    jst_x, jst_y = u3["R:5-Pin JST"]
    m2 = c.motor(770, jst_y, "M2", "28BYJ-48 (5V)")
    c.wire(jst_x, jst_y, m2["left"][0], m2["left"][1], WIRE_SIG, 2.6)
    # External +5V rail cleanly fed from right of D9 (net flag style below D9 wire)
    c.wire(350, u2["L:Red (+5V Ext)"][1], u2["L:Red (+5V Ext)"][0], u2["L:Red (+5V Ext)"][1], WIRE_PWR)
    c.dot(350, u2["L:Red (+5V Ext)"][1], WIRE_PWR)
    c.polywire([(350, u2["L:Red (+5V Ext)"][1]), (350, u3["L:+5V Ext"][1]), u3["L:+5V Ext"]], WIRE_PWR)
    c.net_flag(350, u2["L:Red (+5V Ext)"][1], "+5V Ext", side="left", color=WIRE_PWR)
    # Shared GND bus cleanly at x=375
    c.wire(u1["R:GND"][0], u1["R:GND"][1], 375, u1["R:GND"][1], WIRE_GND)
    c.wire(375, u2["L:Brown (GND)"][1], 375, u3["L:GND"][1], WIRE_GND)
    c.wire(375, u2["L:Brown (GND)"][1], u2["L:Brown (GND)"][0], u2["L:Brown (GND)"][1], WIRE_GND)
    c.wire(375, u3["L:GND"][1], u3["L:GND"][0], u3["L:GND"][1], WIRE_GND)
    c.dot(375, u1["R:GND"][1], WIRE_GND)
    c.gnd(375, u3["L:GND"][1], "Common GND")
    c.note_box(40, 425, 502, 130, [
        "Stepper constructor MUST swap middle pins: Stepper(2048, 4, 6, 5, 7)!",
        "Servo.h hijacks Timer1 on Uno -> disables analogWrite() on D9 and D10.",
        "Use external 5V + Common GND so servo/stepper peaks never brown out Uno.",
    ])
    c.save(os.path.join(COMP_OUT, "28-servo-sg90-and-stepper-28byj48.png"))

    # 29 - L298N Dual H-Bridge + TT Motors (Kit 03 conflict-free map)
    c = SchemCanvas("29 — L298N Dual H-Bridge & TT Gear Motors", "Kit 03 Pin Map: ENA=D5, ENB=D6, IN1..4=D4/7/8/12", "C-29")
    u1 = c.ic_block(55, 95, 165, 290, "U1", "ARDUINO UNO R3", right_pins=["D5 (~ENA)", "D4 / D7 (IN1/2)", "D6 (~ENB)", "D8 / D12 (IN3/4)", "GND (Shared)"])
    u2 = c.ic_block(405, 95, 215, 290, "U2", "L298N H-BRIDGE",
                    left_pins=["ENA (no jumper)", "IN1 / IN2", "ENB (no jumper)", "IN3 / IN4", "GND", "VMS (+6..12V)"],
                    right_pins=["OUT1 (+L)", "OUT2 (-L)", "OUT3 (+R)", "OUT4 (-R)"])
    for idx, (up, mp, col) in enumerate([
        ("D5 (~ENA)", "ENA (no jumper)", WIRE_SIG),
        ("D4 / D7 (IN1/2)", "IN1 / IN2", WIRE_SIG),
        ("D6 (~ENB)", "ENB (no jumper)", WIRE_SIG),
        ("D8 / D12 (IN3/4)", "IN3 / IN4", WIRE_SIG),
        ("GND (Shared)", "GND", WIRE_GND),
    ]):
        mx = 275 + idx * 18
        c.polywire([u1[f"R:{up}"], (mx, u1[f"R:{up}"][1]), (mx, u2[f"L:{mp}"][1]), u2[f"L:{mp}"]], col)
    c.net_flag(u2["L:VMS (+6..12V)"][0], u2["L:VMS (+6..12V)"][1], "+6..9V Bat", side="left", color=WIRE_PWR)
    c.gnd(347, u1["R:GND (Shared)"][1])
    c.dot(347, u1["R:GND (Shared)"][1], WIRE_GND)
    # Two TT Motors on right
    ml = c.motor(780, 170, "M_L", "Left TT (×2)")
    mr = c.motor(780, 315, "M_R", "Right TT (×2)")
    c.polywire([u2["R:OUT1 (+L)"], (ml["top"][0], u2["R:OUT1 (+L)"][1]), ml["top"]], WIRE_SIG)
    c.polywire([u2["R:OUT2 (-L)"], (ml["bot"][0], u2["R:OUT2 (-L)"][1]), ml["bot"]], WIRE_SIG)
    c.polywire([u2["R:OUT3 (+R)"], (mr["top"][0], u2["R:OUT3 (+R)"][1]), mr["top"]], WIRE_SIG)
    c.polywire([u2["R:OUT4 (-R)"], (mr["bot"][0], u2["R:OUT4 (-R)"][1]), mr["bot"]], WIRE_SIG)
    c.note_box(40, 425, 502, 130, [
        "Remove plastic jumpers on ENA & ENB before wiring D5 & D6 PWM!",
        "L298N drops ~2V internally -> start PWM >= 130 so TT motors overcome friction.",
        "Always tie Battery (-), L298N GND, and Arduino Uno GND together.",
    ])
    c.save(os.path.join(COMP_OUT, "29-l298n-tt-motors-and-shield.png"))

    # 30 - ESP32 DevKit (3.3V LED + 1k/2k 5V->3.3V Level Shifter — ZERO crossings!)
    c = SchemCanvas("30 — ESP32 DevKit (3.3V Logic & 5V Divider)", "GPIO23 -> 220R -> Blue LED | 5V Sensor -> 1k/2k -> GPIO", "C-30", voltage="3.3 V ONLY!")
    u1 = c.ic_block(55, 95, 185, 290, "U1", "ESP32 DEVKIT (3.3V)", right_pins=["GPIO34 (ADC1 IN)", "GPIO21/22 (I2C)", "GPIO23 (OUT)", "3V3", "GND"])
    x34, y34 = u1["R:GPIO34 (ADC1 IN)"]
    x23, y23 = u1["R:GPIO23 (OUT)"]
    x3v, y3v = u1["R:3V3"]
    xg, yg = u1["R:GND"]
    # 5V -> 3.3V Voltage Divider cleanly on the right (x=760)
    dx = 760
    c.vcc(dx, 90, "5V Sensor Out")
    c.resistor_v(dx, 90, y34, "R2", "1 kΩ")
    c.dot(dx, y34, WIRE_SIG)
    c.wire(x34, y34, dx, y34, WIRE_SIG)
    c.text(630, y34 - 10, "3.33V Safe!", font=c.f_pin, fill=WIRE_SIG, anchor="mb")
    c.resistor_v(dx, y34, yg, "R3", "2 kΩ (2×1k)")
    # I2C net flag cleanly in middle
    c.wire(u1["R:GPIO21/22 (I2C)"][0], u1["R:GPIO21/22 (I2C)"][1], u1["R:GPIO21/22 (I2C)"][0] + 18, u1["R:GPIO21/22 (I2C)"][1], WIRE_SIG)
    c.net_flag(u1["R:GPIO21/22 (I2C)"][0] + 18, u1["R:GPIO21/22 (I2C)"][1], "3.3V I2C (OLED/IMU)", color=WIRE_SIG)
    # Web-controlled blue LED on GPIO23 (below I2C, zero crossings!)
    c.resistor_h(x23, 455, y23, "R1", "220 Ω")
    c.wire(455, y23, 520, y23, WIRE_SIG)
    c.led_v(520, y23, yg, "D1", "Blue LED (~5mA)", color=(37, 99, 235))
    # 3V3 rail flag
    c.wire(x3v, y3v, x3v + 18, y3v, (234, 88, 12))
    c.net_flag(x3v + 18, y3v, "+3.3V Logic Rail", color=(234, 88, 12))
    # Common GND bottom rail
    c.wire(xg, yg, dx, yg, WIRE_GND)
    c.dot(520, yg, WIRE_GND)
    c.dot(dx, yg, WIRE_GND)
    c.gnd(dx, yg)
    c.note_box(40, 425, 502, 130, [
        "STRICT 3.3V RULE: ESP32 GPIOs are NOT 5V tolerant -> always use R2/R3 divider!",
        "When Wi-Fi is active, ADC2 is locked -> use ADC1 (GPIO32..39) for analogRead().",
        "Avoid pulling strapping pins (GPIO0, 2, 12, 15) externally during boot.",
    ])
    c.save(os.path.join(COMP_OUT, "30-esp32-devkit-wireless.png"))


# ============================================================================
# 10 Kit 03 4WD Smart Robot Car Electrical Schematics (EN + PL)
# ============================================================================
def build_kit03_schematics(lang: str = "en") -> None:
    global CURRENT_LANG
    CURRENT_LANG = lang
    KIT3_OUT = KIT3_PNG_EN if lang == "en" else KIT3_PNG_PL
    os.makedirs(KIT3_OUT, exist_ok=True)

    # 00 - Dual-Domain Power Architecture
    c = SchemCanvas("Kit 03 / 00 — Power Architecture", "4xAA (6V) -> L298N VMS | USB/Reg 5V -> Uno + Shield", "K3-00")
    bt = c.ic_block(55, 120, 165, 190, "BT1", "4xAA BATTERY", right_pins=["+6V (Motor)", "GND (-)"])
    u2 = c.ic_block(350, 100, 195, 150, "U2", "L298N DRIVER", left_pins=["VMS (+6V)", "GND"], right_pins=["4x TT Motors"])
    u1 = c.ic_block(350, 280, 195, 120, "U1", "UNO + SHIELD V5", left_pins=["USB / 5V", "GND (Shared)"])
    c.wire(bt["R:+6V (Motor)"][0], bt["R:+6V (Motor)"][1], u2["L:VMS (+6V)"][0], u2["L:VMS (+6V)"][1], WIRE_PWR)
    c.polywire([bt["R:GND (-)"], (285, bt["R:GND (-)"][1]), (285, u2["L:GND"][1]), u2["L:GND"]], WIRE_GND)
    c.dot(285, bt["R:GND (-)"][1], WIRE_GND)
    c.polywire([(285, bt["R:GND (-)"][1]), (285, u1["L:GND (Shared)"][1]), u1["L:GND (Shared)"]], WIRE_GND)
    c.gnd(285, u1["L:GND (Shared)"][1], "Common GND")
    c.vcc(260, u1["L:USB / 5V"][1], "USB 5V")
    c.wire(260, u1["L:USB / 5V"][1], u1["L:USB / 5V"][0], u1["L:USB / 5V"][1], WIRE_PWR)
    c.net_flag(u2["R:4x TT Motors"][0], u2["R:4x TT Motors"][1], "OUT1..OUT4")
    c.note_box(40, 425, 520, 130, [
        "Separate motor battery (6-9V) from Uno logic so motor spikes don't reset Uno.",
        "On Sensor Shield V5, remove SEL jumper whenever external 5V feeds the screw block!",
        "Unify ALL grounds (Battery -, L298N GND, Uno GND) at a single star point.",
    ])
    c.save(os.path.join(KIT3_OUT, "00-power-schematic.png"))

    # 01 - Chassis & 4x TT Motor Parallel Wiring (Strictly Orthogonal!)
    c = SchemCanvas("Kit 03 / 01 — 4WD Motor Parallel Pairing", "Left Front+Rear -> OUT1/2 | Right Front+Rear -> OUT3/4", "K3-01")
    u2 = c.ic_block(75, 105, 195, 260, "U2", "L298N OUTPUTS", right_pins=["OUT1 (L+)", "OUT2 (L-)", "OUT3 (R+)", "OUT4 (R-)"])
    m1 = c.motor(470, 155, "M_FL", "Front-Left")
    m2 = c.motor(680, 155, "M_RL", "Rear-Left")
    m3 = c.motor(470, 310, "M_FR", "Front-Right")
    m4 = c.motor(680, 310, "M_RR", "Rear-Right")
    # Parallel Left pair (orthogonal Manhattan routing)
    c.polywire([u2["R:OUT1 (L+)"], (350, u2["R:OUT1 (L+)"][1]), (350, 115), (m1["top"][0], 115), m1["top"]], WIRE_PWR)
    c.polywire([(m1["top"][0], 115), (m2["top"][0], 115), m2["top"]], WIRE_PWR)
    c.dot(m1["top"][0], 115, WIRE_PWR)
    c.polywire([u2["R:OUT2 (L-)"], (350, u2["R:OUT2 (L-)"][1]), (350, 195), (m1["bot"][0], 195), m1["bot"]], WIRE_SIG)
    c.polywire([(m1["bot"][0], 195), (m2["bot"][0], 195), m2["bot"]], WIRE_SIG)
    c.dot(m1["bot"][0], 195, WIRE_SIG)
    # Parallel Right pair (orthogonal Manhattan routing)
    c.polywire([u2["R:OUT3 (R+)"], (350, u2["R:OUT3 (R+)"][1]), (350, 270), (m3["top"][0], 270), m3["top"]], WIRE_PWR)
    c.polywire([(m3["top"][0], 270), (m4["top"][0], 270), m4["top"]], WIRE_PWR)
    c.dot(m3["top"][0], 270, WIRE_PWR)
    c.polywire([u2["R:OUT4 (R-)"], (350, u2["R:OUT4 (R-)"][1]), (350, 350), (m3["bot"][0], 350), m3["bot"]], WIRE_SIG)
    c.polywire([(m3["bot"][0], 350), (m4["bot"][0], 350), m4["bot"]], WIRE_SIG)
    c.dot(m3["bot"][0], 350, WIRE_SIG)
    c.note_box(40, 425, 502, 130, [
        "Wire both Left TT motors in parallel to OUT1/OUT2 (same spin direction!).",
        "Wire both Right TT motors in parallel to OUT3/OUT4 (reverse pair if opposite).",
        "Mount 20-slot encoder discs on rear inner shafts before tightening brackets.",
    ])
    c.save(os.path.join(KIT3_OUT, "01-chassis-motors-schematic.png"))

    # 02 - L298N Motor Driver
    draw_standard_uno_module(
        os.path.join(KIT3_OUT, "02-l298n-schematic.png"), "K3-02",
        "Kit 03 / 02 — L298N H-Bridge Pin Map", "ENA=D5, ENB=D6, IN1=D4, IN2=D7, IN3=D8, IN4=D12",
        "U2", "L298N DRIVER",
        [("D5 (~PWM)", "ENA", "sig"), ("D4 / D7", "IN1 / IN2", "sig"), ("D6 (~PWM)", "ENB", "sig"),
         ("D8 / D12", "IN3 / IN4", "sig"), ("GND", "GND + Bat(-)", "gnd")],
        notes=[
            "D9 & D10 are deliberately left free for Servo.h (Timer1) and HC-SR04!",
            "Pull ENA & ENB jumpers off so D5 & D6 modulate motor speed (0..255).",
        ],
    )

    # 03 - Sensor Shield V5 Breakout
    draw_standard_uno_module(
        os.path.join(KIT3_OUT, "03-sensor-shield-schematic.png"), "K3-03",
        "Kit 03 / 03 — Sensor Shield V5 Distribution", "Clean S/V/G 3-Pin Rails for Motors, Servo & Sensors",
        "SH1", "SENSOR SHIELD V5",
        [("D4..D8,D12", "L298N Control", "sig"), ("D9 (S/V/G)", "SG90 Servo", "sig"),
         ("D10/D11", "HC-SR04 TRIG/ECHO", "sig"), ("A0/A1/A2", "3x IR Trackers", "sig"), ("GND / 5V", "Power Rails (SEL!)", "pwr")],
        notes=[
            "Every digital & analog header provides dedicated Signal (S), +5V (V), GND (G).",
            "REMOVE the 'SEL' jumper when supplying external 5V to the blue power terminal!",
        ],
    )

    # 04 - 4WD Drive & PWM Speed Control
    draw_standard_uno_module(
        os.path.join(KIT3_OUT, "04-drive-pwm-schematic.png"), "K3-04",
        "Kit 03 / 04 — Differential Drive & PWM Trim", "Left Channel (D5/D4/D7) & Right Channel (D6/D8/D12)",
        "U2", "L298N (DIFF DRIVE)",
        [("D5 (~PWM L)", "ENA (Left Speed)", "sig"), ("D4 / D7", "IN1/IN2 (Left Dir)", "sig"),
         ("D6 (~PWM R)", "ENB (Right Speed)", "sig"), ("D8 / D12", "IN3/IN4 (Right Dir)", "sig"), ("GND", "Common GND", "gnd")],
        notes=[
            "Differential steering: Left > Right turns right; Left = -Right pivots in place.",
            "Apply LEFT_TRIM / RIGHT_TRIM scale factors if one gearbox runs faster.",
        ],
    )

    # 05 - Ultrasonic HC-SR04 Distance
    draw_standard_uno_module(
        os.path.join(KIT3_OUT, "05-ultrasonic-schematic.png"), "K3-05",
        "Kit 03 / 05 — HC-SR04 Ultrasonic Sensor", "TRIG=D10 (10us), ECHO=D11 (Timeout 30ms), 5V & GND",
        "US1", "HC-SR04 SONAR",
        [("5V", "VCC", "pwr"), ("D10 (OUT)", "TRIG", "sig"), ("D11 (IN)", "ECHO", "sig"), ("GND", "GND", "gnd")],
        notes=[
            "Wait >= 60 ms between pings; always pass 30000UL timeout to pulseIn().",
            "Median-of-3 filtering rejects random floor/table reflections cleanly.",
        ],
    )

    # 06 - Servo SG90 + Ultrasonic Pan Turret
    draw_standard_uno_module(
        os.path.join(KIT3_OUT, "06-servo-pan-schematic.png"), "K3-06",
        "Kit 03 / 06 — SG90 Pan Turret + HC-SR04", "Servo on D9 (Timer1) + Sonar on D10/D11 (No Conflict!)",
        "TURRET", "SG90 + HC-SR04",
        [("D9 (Timer1)", "SG90 Orange SIG", "sig"), ("D10 / D11", "HC-SR04 TRIG/ECHO", "sig"),
         ("5V Rail", "Servo + Sonar VCC", "pwr"), ("GND", "Common GND", "gnd")],
        notes=[
            "Because L298N PWM uses D5/D6 (Timer0), Servo.h on D9 (Timer1) causes ZERO conflict!",
            "Clamp sweep inside 25°..155° and pause ~250 ms after each move before pinging.",
        ],
    )

    # 07 - Autonomous Obstacle Avoidance Integration
    draw_standard_uno_module(
        os.path.join(KIT3_OUT, "07-obstacle-avoidance-schematic.png"), "K3-07",
        "Kit 03 / 07 — Full Obstacle Avoidance Loop", "HC-SR04 + SG90 Turret + L298N 4WD State Machine",
        "ROBOT", "SUBSYSTEM BUS",
        [("D5/6 + D4/7/8/12", "L298N Drive", "sig"), ("D9 (Timer1)", "SG90 Turret", "sig"),
         ("D10 / D11", "HC-SR04 Sonar", "sig"), ("5V / 6V Bat", "Dual Power + GND", "pwr")],
        notes=[
            "State machine: CRUISE -> STOP (<28 cm) -> SCAN LEFT/RIGHT -> TURN -> CRUISE.",
            "Always lift wheels on a test block before uploading new autonomy code!",
        ],
    )

    # 08 - 3-Channel IR Line Following
    c = SchemCanvas("Kit 03 / 08 — 3-Channel IR Line Tracker Array", "Left=A0, Center=A1, Right=A2 (TCRT5000) -> Uno + L298N", "K3-08")
    u1 = c.ic_block(55, 95, 175, 280, "U1", "ARDUINO UNO R3", right_pins=["5V", "A0 (IR Left)", "A1 (IR Center)", "A2 (IR Right)", "D4..8,D12 (L298N)", "GND"])
    sL = c.ic_block(515, 85, 200, 82, "IR_L", "LEFT TCRT5000", left_pins=["OUT / DO", "VCC / GND"])
    sC = c.ic_block(515, 185, 200, 82, "IR_C", "CENTER TCRT5000", left_pins=["OUT / DO", "VCC / GND"])
    sR = c.ic_block(515, 285, 200, 82, "IR_R", "RIGHT TCRT5000", left_pins=["OUT / DO", "VCC / GND"])
    c.polywire([u1["R:A0 (IR Left)"], (390, u1["R:A0 (IR Left)"][1]), (390, sL["L:OUT / DO"][1]), sL["L:OUT / DO"]], WIRE_SIG)
    c.polywire([u1["R:A1 (IR Center)"], (412, u1["R:A1 (IR Center)"][1]), (412, sC["L:OUT / DO"][1]), sC["L:OUT / DO"]], WIRE_SIG)
    c.polywire([u1["R:A2 (IR Right)"], (434, u1["R:A2 (IR Right)"][1]), (434, sR["L:OUT / DO"][1]), sR["L:OUT / DO"]], WIRE_SIG)
    # 5V / GND bus cleanly at x=465 (well right of L298N flag!)
    c.polywire([u1["R:5V"], (465, u1["R:5V"][1]), (465, sR["L:VCC / GND"][1])], WIRE_PWR)
    c.vcc(465, u1["R:5V"][1], "+5V / GND Bus")
    c.dot(465, u1["R:5V"][1], WIRE_PWR)
    for s in (sL, sC, sR):
        c.wire(465, s["L:VCC / GND"][1], s["L:VCC / GND"][0], s["L:VCC / GND"][1], WIRE_PWR)
        c.dot(465, s["L:VCC / GND"][1], WIRE_PWR)
    c.net_flag(u1["R:D4..8,D12 (L298N)"][0] + 16, u1["R:D4..8,D12 (L298N)"][1], "To L298N Drive", color=WIRE_SIG)
    c.wire(u1["R:D4..8,D12 (L298N)"][0], u1["R:D4..8,D12 (L298N)"][1], u1["R:D4..8,D12 (L298N)"][0] + 16, u1["R:D4..8,D12 (L298N)"][1], WIRE_SIG)
    c.gnd(u1["R:GND"][0] + 24, u1["R:GND"][1])
    c.wire(u1["R:GND"][0], u1["R:GND"][1], u1["R:GND"][0] + 24, u1["R:GND"][1], WIRE_GND)
    c.note_box(40, 425, 502, 130, [
        "Mount IR emitters ~10-15 mm above the floor; tune each blue trimpot over black tape.",
        "Digital pattern (L,C,R): 010=Straight, 100=Steer Left, 001=Steer Right, 000=Search.",
        "All 3 IR sensors use A0/A1/A2 — zero overlap with L298N, Servo, or HC-SR04!",
    ])
    c.save(os.path.join(KIT3_OUT, "08-line-following-schematic.png"))

    # 09 - ESP32 + MP1584 + OLED Upgrade Architecture
    c = SchemCanvas("Kit 03 / 09 — ESP32 Wi-Fi + MP1584 Upgrade", "2S Li-ion -> MP1584 (5V) -> ESP32 + 1k/2k ECHO Divider", "K3-09", voltage="3.3 V ESP32!")
    u1 = c.ic_block(55, 95, 180, 290, "U1", "ESP32 DEVKIT (3.3V)", right_pins=["GPIO25/26 (ENA/B)", "GPIO16..19 (IN1..4)", "GPIO21/22 (I2C)", "GPIO34 (ECHO 3.3V)", "GND"])
    u2 = c.ic_block(420, 95, 210, 200, "U2", "L298N + OLED", left_pins=["ENA / ENB (PWM)", "IN1..IN4 (Dir)", "OLED SDA/SCL", "GND"])
    c.wire(u1["R:GPIO25/26 (ENA/B)"][0], u1["R:GPIO25/26 (ENA/B)"][1], u2["L:ENA / ENB (PWM)"][0], u2["L:ENA / ENB (PWM)"][1], WIRE_SIG)
    c.polywire([u1["R:GPIO16..19 (IN1..4)"], (330, u1["R:GPIO16..19 (IN1..4)"][1]), (330, u2["L:IN1..IN4 (Dir)"][1]), u2["L:IN1..IN4 (Dir)"]], WIRE_SIG)
    c.polywire([u1["R:GPIO21/22 (I2C)"], (355, u1["R:GPIO21/22 (I2C)"][1]), (355, u2["L:OLED SDA/SCL"][1]), u2["L:OLED SDA/SCL"]], WIRE_SIG)
    # 5V HC-SR04 ECHO -> 1k/2k divider -> GPIO34
    dx = 760
    y34 = u1["R:GPIO34 (ECHO 3.3V)"][1]
    x34 = u1["R:GPIO34 (ECHO 3.3V)"][0]
    xg, yg = u1["R:GND"]
    c.vcc(dx, 145, "HC-SR04 ECHO (5V)")
    c.resistor_v(dx, 145, y34, "R1", "1 kΩ")
    c.dot(dx, y34, WIRE_SIG)
    c.wire(x34, y34, dx, y34, WIRE_SIG)
    c.text(695, y34 - 10, "3.33V Safe!", font=c.f_pin, fill=WIRE_SIG, anchor="mb")
    c.resistor_v(dx, y34, yg, "R2", "2 kΩ")
    c.wire(xg, yg, dx, yg, WIRE_GND)
    # Connect U2 GND cleanly down to bottom GND rail!
    c.polywire([u2["L:GND"], (380, u2["L:GND"][1]), (380, yg)], WIRE_GND)
    c.dot(380, yg, WIRE_GND)
    c.dot(dx, yg, WIRE_GND)
    c.gnd(dx, yg)
    c.note_box(40, 425, 502, 130, [
        "CRITICAL: Step 5V HC-SR04 ECHO down via R1=1kΩ / R2=2kΩ to 3.33V for ESP32!",
        "L298N accepts 3.3V logic HIGH cleanly (~2.3V threshold); power ESP32 via MP1584 5V.",
        "OLED 128x32 (0x3C) and MPU6050 (0x68) share GPIO21/22 natively at 3.3V.",
    ])
    c.save(os.path.join(KIT3_OUT, "09-esp32-upgrade-schematic.png"))


# ============================================================================
# 20 Kit 01 (Arduino Uno R3 Starter Kit) Electrical Schematics (EN)
# ============================================================================
def build_kit01_schematics() -> None:
    global CURRENT_LANG
    CURRENT_LANG = "en"
    OUT = KIT1_PNG_EN
    os.makedirs(OUT, exist_ok=True)

    # 01 - Blinking LED (00-blink: built-in LED on D13 + optional external)
    c = SchemCanvas("Kit 01-01 — Blinking Built-in LED", "Uno D13 (LED_BUILTIN) -> Onboard L LED (+ Optional External LED)", "K1-01")
    u1 = c.ic_block(75, 125, 185, 200, "U1", "ARDUINO UNO R3", right_pins=["D13 (LED_BUILTIN)", "GND"])
    x1, y1 = u1["R:D13 (LED_BUILTIN)"]
    xg, yg = u1["R:GND"]
    c.wire(x1, y1, 315, y1, WIRE_SIG)
    c.dot(315, y1, WIRE_SIG)
    # Branch 1: Onboard LED L
    c.resistor_h(315, 445, y1, "R_ON", "1 kΩ (onboard)")
    c.wire(445, y1, 490, y1, WIRE_SIG)
    c.led_v(490, y1, yg, "L", "Onboard LED")
    # Branch 2: Optional External LED
    c.wire(315, y1, 315, 110, WIRE_SIG)
    c.resistor_h(315, 580, 110, "R1 (opt.)", "220 Ω")
    c.wire(580, 110, 650, 110, WIRE_SIG)
    c.led_v(650, 110, yg, "D1 (opt.)", "External 5mm LED")
    c.wire(xg, yg, 650, yg, WIRE_GND)
    c.dot(490, yg, WIRE_GND)
    c.gnd(490, yg)
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/00-blink — zero external wiring needed.",
        "Uno drives built-in LED 'L' on D13 through an onboard op-amp buffer.",
        "Optional external LED on D13 requires R1 = 220 Ω in series to GND.",
    ])
    c.save(os.path.join(OUT, "01-blinking-led.png"))

    # 02 - LED + Push Buttons (01-led-buttons: D9 LED, D10 ON, D11 OFF)
    c = SchemCanvas("Kit 01-02 — LED & Push Buttons", "D9 LED (220 Ω) + D10 (ON) / D11 (OFF) INPUT_PULLUP to GND", "K1-02")
    u1 = c.ic_block(70, 100, 175, 255, "U1", "ARDUINO UNO R3", right_pins=["D9 (LED)", "D10 (ON)", "D11 (OFF)", "GND"])
    x9, y9 = u1["R:D9 (LED)"]
    x10, y10 = u1["R:D10 (ON)"]
    x11, y11 = u1["R:D11 (OFF)"]
    xg, yg = u1["R:GND"]
    c.resistor_h(x9, 415, y9, "R1", "220 Ω")
    c.wire(415, y9, 480, y9, WIRE_SIG)
    c.led_v(480, y9, yg, "D1", "LED 5mm")
    c.pushbutton_h(x10, 620, y10, "SW1", "ON (Active LOW)")
    c.wire(620, y10, 620, yg, WIRE_GND)
    c.pushbutton_h(x11, 745, y11, "SW2", "OFF (Active LOW)")
    c.wire(745, y11, 745, yg, WIRE_GND)
    c.wire(xg, yg, 745, yg, WIRE_GND)
    for gx in (480, 620):
        c.dot(gx, yg, WIRE_GND)
    c.gnd(480, yg)
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/01-led-buttons (DemoButtons).",
        "D10 and D11 enable internal pull-ups (~35 kΩ to 5V) via INPUT_PULLUP.",
        "Pressed button pulls pin to GND -> digitalRead() returns LOW.",
    ])
    c.save(os.path.join(OUT, "02-led-push-button.png"))

    # 03 - RGB LED (02-rgb-led: D3=R, D5=G, D6=B, Common Cathode -> GND)
    c = SchemCanvas("Kit 01-03 — Common-Cathode RGB LED (PWM)", "Uno D3 (R), D5 (G), D6 (B) via 3x 220 Ω -> RGB Common Cathode", "K1-03")
    u1 = c.ic_block(70, 100, 175, 255, "U1", "ARDUINO UNO R3", right_pins=["D3~ (RED)", "D5~ (GREEN)", "D6~ (BLUE)", "GND"])
    u2 = c.ic_block(510, 100, 195, 255, "D1", "RGB LED (CC)", left_pins=["R (Anode)", "G (Anode)", "B (Anode)", "COM (Cathode)"])
    for idx, (up, mp) in enumerate([("D3~ (RED)", "R (Anode)"), ("D5~ (GREEN)", "G (Anode)"), ("D6~ (BLUE)", "B (Anode)")]):
        x1, y1 = u1[f"R:{up}"]
        x2, _ = u2[f"L:{mp}"]
        c.resistor_h(x1, x2, y1, f"R{idx+1}", "220 Ω")
    xg, yg = u1["R:GND"]
    xg2, _ = u2["L:COM (Cathode)"]
    c.wire(xg, yg, xg2, yg, WIRE_GND)
    c.dot((xg + xg2) / 2, yg, WIRE_GND)
    c.gnd((xg + xg2) / 2, yg)
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/02-rgb-led — uses 8-bit PWM analogWrite(0..255).",
        "Each color die requires its own 220 Ω resistor (different Vf: R~2.0V, G/B~3.2V).",
        "Common-cathode longest leg connects to GND.",
    ])
    c.save(os.path.join(OUT, "03-rgb-led.png"))

    # 04 - Active Buzzer (03-buzzer Active: D12, 5V, GND)
    draw_standard_uno_module(
        os.path.join(OUT, "04-active-buzzer.png"), "K1-04",
        "Kit 01-04 — Active Buzzer Module (DC On/Off)",
        "Uno D12 -> Active Buzzer Module S (Fixed Internal Oscillator)",
        "BZ1", "ACTIVE BUZZER 5V",
        [("5V", "VCC (+)", "pwr"), ("D12", "S (Signal)", "sig"), ("GND", "GND (-)", "gnd")],
        notes=[
            "Sketch: projects/03-buzzer (set BUZZER = Active).",
            "Active buzzer has an internal oscillator: digitalWrite(12, HIGH) beeps.",
            "Do not drive an active buzzer with tone() — use simple digital ON/OFF.",
        ],
    )

    # 05 - Passive Buzzer (03-buzzer Passive: D12 -> BZ1 -> GND)
    c = SchemCanvas("Kit 01-05 — Passive Piezo Buzzer (tone())", "Uno D12 (Square Wave Frequency) -> Passive Piezo -> GND", "K1-05")
    u1 = c.ic_block(75, 120, 175, 210, "U1", "ARDUINO UNO R3", right_pins=["D12 (tone)", "GND"])
    x1, y1 = u1["R:D12 (tone)"]
    xg, yg = u1["R:GND"]
    c.wire(x1, y1, 430, y1, WIRE_SIG)
    c.buzzer_v(430, y1, yg, "BZ1", "Passive Piezo")
    c.wire(xg, yg, 430, yg, WIRE_GND)
    c.dot(340, yg, WIRE_GND)
    c.gnd(340, yg)
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/03-buzzer (set BUZZER = Passive).",
        "Passive piezo has no internal oscillator — needs AC/square wave via tone(12, Hz).",
        "Call noTone(12) to silence; tone() works on any digital pin.",
    ])
    c.save(os.path.join(OUT, "05-passive-buzzer.png"))

    # 06 - 74HC595 Eight LEDs (04-shift-register LedChase: D8=DS, D9=STCP, D10=SHCP)
    c = SchemCanvas("Kit 01-06 — 74HC595 Driving Eight LEDs", "Uno D8 (DS), D9 (STCP), D10 (SHCP) -> 74HC595 -> 8x 220 Ω + 8x LED", "K1-06")
    u1 = c.ic_block(55, 95, 165, 260, "U1", "ARDUINO UNO R3", right_pins=["D8 (DATA)", "D9 (LATCH)", "D10 (CLK)", "5V", "GND"])
    u2 = c.ic_block(335, 95, 195, 260, "U2", "74HC595N (DIP-16)",
                    left_pins=["DS (14)", "STCP (12)", "SHCP (11)", "VCC/MR (16,10)", "GND/OE (8,13)"],
                    right_pins=["Q0..Q7 (15,1..7)"])
    for (up, mp, col) in [
        ("D8 (DATA)", "DS (14)", WIRE_SIG),
        ("D9 (LATCH)", "STCP (12)", WIRE_SIG),
        ("D10 (CLK)", "SHCP (11)", WIRE_SIG),
        ("5V", "VCC/MR (16,10)", WIRE_PWR),
        ("GND", "GND/OE (8,13)", WIRE_GND),
    ]:
        c.wire(*u1[f"R:{up}"], *u2[f"L:{mp}"], col)
    xq, yq = u2["R:Q0..Q7 (15,1..7)"]
    c.resistor_h(xq, 695, yq, "R1..R8", "8x 220 Ω")
    c.wire(695, yq, 760, yq, WIRE_SIG)
    c.led_v(760, yq, 360, "D1..D8", "8x 5mm LED")
    c.gnd(760, 360)
    c.dot(280, u1["R:5V"][1], WIRE_PWR)
    c.vcc(280, u1["R:5V"][1], "+5V")
    c.dot(280, u1["R:GND"][1], WIRE_GND)
    c.gnd(280, u1["R:GND"][1])
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/04-shift-register (set DEMO = LedChase, MSBFIRST).",
        "Tie MR (pin 10) to +5V and OE (pin 13) to GND so outputs stay active.",
        "Each output Q0..Q7 needs its own 220 Ω resistor to limit total IC current < 70 mA.",
    ])
    c.save(os.path.join(OUT, "06-74hc595-eight-leds.png"))

    # 07 - Photoresistor + 74HC595 Light Bar (04-shift-register LightBar)
    c = SchemCanvas("Kit 01-07 — Photoresistor (LDR) + 8-LED Light Bar", "A0 LDR Divider (5V -> LDR -> A0 -> 10 kΩ -> GND) + 74HC595 LEDs", "K1-07")
    u1 = c.ic_block(55, 85, 165, 290, "U1", "ARDUINO UNO R3", right_pins=["A0 (LDR)", "D8 (DS)", "D9 (STCP)", "D10 (SHCP)", "5V", "GND"])
    u2 = c.ic_block(505, 115, 225, 240, "U2", "74HC595 + 8x LED BAR",
                    left_pins=["DS (14)", "STCP (12)", "SHCP (11)", "VCC/MR (+5V)", "GND/OE"])
    # LDR voltage divider between U1 and U2
    xa, ya = u1["R:A0 (LDR)"]
    div_x = 345
    c.vcc(div_x, 82, "+5V")
    c.resistor_v(div_x, 82, ya, "LDR1", "Photoresistor")
    c.dot(div_x, ya, WIRE_SIG)
    c.wire(xa, ya, div_x, ya, WIRE_SIG)
    c.resistor_v(div_x, ya, 355, "R_PD", "10 kΩ")
    c.gnd(div_x, 355)
    # 74HC595 bus lines routed cleanly under divider
    for up, mp, col, jy in [
        ("D8 (DS)", "DS (14)", WIRE_SIG, 395),
        ("D9 (STCP)", "STCP (12)", WIRE_SIG, 405),
        ("D10 (SHCP)", "SHCP (11)", WIRE_SIG, 415),
    ]:
        x1, y1 = u1[f"R:{up}"]
        x2, y2 = u2[f"L:{mp}"]
        c.polywire([(x1, y1), (425, y1), (425, y2), (x2, y2)], col)
    c.polywire([u1["R:5V"], (445, u1["R:5V"][1]), (445, u2["L:VCC/MR (+5V)"][1]), u2["L:VCC/MR (+5V)"]], WIRE_PWR)
    c.polywire([u1["R:GND"], (465, u1["R:GND"][1]), (465, u2["L:GND/OE"][1]), u2["L:GND/OE"]], WIRE_GND)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/04-shift-register (set DEMO = LightBar, LSBFIRST).",
        "LDR resistance drops in bright light -> voltage divider updates A0 (0..1023).",
        "Q0..Q7 drive eight 5mm LEDs via eight 220 Ω resistors as a light meter.",
    ])
    c.save(os.path.join(OUT, "07-photoresistor.png"))

    # 08 - 74HC595 + 1-Digit 7-Segment (04-shift-register SevenSegment)
    c = SchemCanvas("Kit 01-08 — 74HC595 + 1-Digit 7-Segment Display", "Uno D8/D9/D10 -> 74HC595 (Q0..Q7) -> 1-Digit Common-Cathode 7-Seg", "K1-08")
    u1 = c.ic_block(55, 95, 160, 260, "U1", "ARDUINO UNO R3", right_pins=["D8 (DS)", "D9 (STCP)", "D10 (SHCP)", "5V", "GND"])
    u2 = c.ic_block(290, 95, 165, 260, "U2", "74HC595N",
                    left_pins=["DS (14)", "STCP (12)", "SHCP (11)", "VCC/MR", "GND/OE"],
                    right_pins=["Q7..Q1 (A..G)", "Q0 (DP)"])
    u3 = c.ic_block(600, 110, 175, 230, "DS1", "1-DIGIT 7-SEG (CC)",
                    left_pins=["SEG A..G", "SEG DP", "COM (Cathode)"])
    for up, mp, col in [("D8 (DS)", "DS (14)", WIRE_SIG), ("D9 (STCP)", "STCP (12)", WIRE_SIG),
                        ("D10 (SHCP)", "SHCP (11)", WIRE_SIG), ("5V", "VCC/MR", WIRE_PWR), ("GND", "GND/OE", WIRE_GND)]:
        c.wire(*u1[f"R:{up}"], *u2[f"L:{mp}"], col)
    c.resistor_h(u2["R:Q7..Q1 (A..G)"][0], u3["L:SEG A..G"][0], u2["R:Q7..Q1 (A..G)"][1], "R1..R7", "220 Ω")
    c.polywire([u2["R:Q0 (DP)"], (525, u2["R:Q0 (DP)"][1]), (525, u3["L:SEG DP"][1]), u3["L:SEG DP"]], WIRE_SIG)
    xc, yc = u3["L:COM (Cathode)"]
    c.wire(xc - 45, yc, xc, yc, WIRE_GND)
    c.gnd(xc - 45, yc)
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/04-shift-register (set DEMO = SevenSegment, LSBFIRST).",
        "Bit order 0bABCDEFGX: Q7=A, Q6=B, Q5=C, Q4=D, Q3=E, Q2=F, Q1=G, Q0=DP.",
        "Common-cathode (COM -> GND); per-segment 220 Ω resistors keep brightness even.",
    ])
    c.save(os.path.join(OUT, "08-74hc595-7seg.png"))

    # 09 - 74HC595 + 4-Digit 7-Segment (05-four-digit-7seg)
    c = SchemCanvas("Kit 01-09 — 74HC595 + 4-Digit 7-Segment Multiplex", "D8..D10 -> 74HC595 (Segments A..G, DP) | D2..D5 -> 4x 220 Ω -> DIG1..4", "K1-09")
    u1 = c.ic_block(45, 75, 165, 315, "U1", "ARDUINO UNO R3",
                    right_pins=["D8 (DS)", "D9 (STCP)", "D10 (SHCP)", "D2 (DIG1)", "D3 (DIG2)", "D4 (DIG3)", "D5 (DIG4)"])
    u2 = c.ic_block(300, 75, 165, 155, "U2", "74HC595N",
                    left_pins=["DS (14)", "STCP (12)", "SHCP (11)"],
                    right_pins=["Q0..Q7 (DP..A)"])
    u3 = c.ic_block(595, 85, 195, 305, "DS1", "4-DIGIT 7-SEG (CC)",
                    left_pins=["SEG A..G, DP", "DIG1 (Cathode)", "DIG2 (Cathode)", "DIG3 (Cathode)", "DIG4 (Cathode)"])
    for up, mp in [("D8 (DS)", "DS (14)"), ("D9 (STCP)", "STCP (12)"), ("D10 (SHCP)", "SHCP (11)")]:
        c.polywire([u1[f"R:{up}"], (255, u1[f"R:{up}"][1]), (255, u2[f"L:{mp}"][1]), u2[f"L:{mp}"]], WIRE_SIG)
    c.polywire([u2["R:Q0..Q7 (DP..A)"], (530, u2["R:Q0..Q7 (DP..A)"][1]), (530, u3["L:SEG A..G, DP"][1]), u3["L:SEG A..G, DP"]], WIRE_SIG)
    for idx, (up, dp) in enumerate([("D2 (DIG1)", "DIG1 (Cathode)"), ("D3 (DIG2)", "DIG2 (Cathode)"),
                                     ("D4 (DIG3)", "DIG3 (Cathode)"), ("D5 (DIG4)", "DIG4 (Cathode)")]):
        x1, y1 = u1[f"R:{up}"]
        x2, y2 = u3[f"L:{dp}"]
        c.polywire([(x1, y1), (320, y1), (320, y2), (400, y2)], WIRE_SIG)
        c.resistor_h(400, x2, y2, f"R{idx+1}", "220 Ω")
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/05-four-digit-7seg (595 VCC/MR->5V, GND/OE->GND).",
        "Drive only ONE digit pin (D2..D5) LOW at a time while others stay HIGH.",
        "Rapid multiplexing cycles DIG1..DIG4 faster than human eye flicker (~60+ Hz).",
    ])
    c.save(os.path.join(OUT, "09-74hc595-4digit-7seg.png"))

    # 10 - Tilt Sensor Alarm (06-proximity-alarms Tilt: D2 Tilt, D12 Buzzer)
    c = SchemCanvas("Kit 01-10 — Tilt Switch Alarm", "SW-520D Tilt Module (D2) -> Active Buzzer (D12) Alarm Output", "K1-10")
    u1 = c.ic_block(55, 95, 175, 255, "U1", "ARDUINO UNO R3", right_pins=["5V", "D2 (TILT)", "D12 (ALARM)", "GND"])
    u2 = c.ic_block(455, 85, 210, 145, "SW1", "TILT MODULE (SW-520D)", left_pins=["VCC", "DO / SIG", "GND"])
    x5, y5 = u1["R:5V"]
    x2, y2 = u1["R:D2 (TILT)"]
    x12, y12 = u1["R:D12 (ALARM)"]
    xg, yg = u1["R:GND"]
    c.polywire([(x5, y5), (340, y5), (340, u2["L:VCC"][1]), u2["L:VCC"]], WIRE_PWR)
    c.dot(340, y5, WIRE_PWR)
    c.vcc(340, y5, "+5V")
    c.polywire([(x2, y2), (360, y2), (360, u2["L:DO / SIG"][1]), u2["L:DO / SIG"]], WIRE_SIG)
    c.polywire([(385, u2["L:GND"][1]), u2["L:GND"]], WIRE_GND)
    c.wire(385, u2["L:GND"][1], 385, yg, WIRE_GND)
    c.dot(385, yg, WIRE_GND)
    c.wire(x12, y12, 540, y12, WIRE_SIG)
    c.buzzer_v(540, y12, yg, "BZ1", "Active Buzzer")
    c.wire(xg, yg, 540, yg, WIRE_GND)
    c.gnd(385, yg)
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/06-proximity-alarms (set MODE = Tilt).",
        "Rolling metal ball closes/opens SW-520D contact -> digital level on D2.",
        "D12 drives active buzzer (or optional LED + 220 Ω) when tilted.",
    ])
    c.save(os.path.join(OUT, "10-tilt-sensor.png"))

    # 11 - HC-SR04 Ultrasonic + Active Buzzer (06-proximity-alarms Ultrasonic)
    c = SchemCanvas("Kit 01-11 — HC-SR04 Ultrasonic Proximity Alarm", "D7 (TRIG), D6 (ECHO) -> HC-SR04 | D12 -> Active Buzzer Alarm", "K1-11")
    u1 = c.ic_block(55, 85, 175, 290, "U1", "ARDUINO UNO R3", right_pins=["5V", "D7 (TRIG)", "D6 (ECHO)", "D12 (BUZZER)", "GND"])
    u2 = c.ic_block(455, 80, 210, 175, "U2", "HC-SR04 ULTRASONIC", left_pins=["VCC (+5V)", "TRIG", "ECHO", "GND"])
    c.polywire([u1["R:5V"], (320, u1["R:5V"][1]), (320, u2["L:VCC (+5V)"][1]), u2["L:VCC (+5V)"]], WIRE_PWR)
    c.dot(320, u1["R:5V"][1], WIRE_PWR)
    c.vcc(320, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:D7 (TRIG)"], (345, u1["R:D7 (TRIG)"][1]), (345, u2["L:TRIG"][1]), u2["L:TRIG"]], WIRE_SIG)
    c.polywire([u1["R:D6 (ECHO)"], (365, u1["R:D6 (ECHO)"][1]), (365, u2["L:ECHO"][1]), u2["L:ECHO"]], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (390, u2["L:GND"][1]), (390, yg)], WIRE_GND)
    c.dot(390, yg, WIRE_GND)
    x12, y12 = u1["R:D12 (BUZZER)"]
    c.wire(x12, y12, 540, y12, WIRE_SIG)
    c.buzzer_v(540, y12, yg, "BZ1", "Active Buzzer")
    c.wire(xg, yg, 540, yg, WIRE_GND)
    c.gnd(390, yg)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/06-proximity-alarms (set MODE = Ultrasonic).",
        "10 µs HIGH pulse on D7 triggers 40 kHz burst; D6 measures echo pulseIn().",
        "Distance (cm) = pulse_us / 58. Active buzzer on D12 sounds below threshold.",
    ])
    c.save(os.path.join(OUT, "11-ultrasonic.png"))

    # 12 - Analog Joystick + PWM LED (07-joystick-sound-relay Joystick)
    c = SchemCanvas("Kit 01-12 — Analog XY Joystick & PWM LED", "KY-023 VRx -> Uno A0 | Uno D9~ -> 220 Ω -> LED -> GND", "K1-12")
    u1 = c.ic_block(55, 85, 175, 285, "U1", "ARDUINO UNO R3", right_pins=["5V", "A0 (VRx)", "D9~ (LED)", "GND"])
    u2 = c.ic_block(455, 85, 200, 145, "J1", "KY-023 XY JOYSTICK", left_pins=["+5V", "VRx (HORZ)", "GND"])
    c.polywire([u1["R:5V"], (320, u1["R:5V"][1]), (320, u2["L:+5V"][1]), u2["L:+5V"]], WIRE_PWR)
    c.dot(320, u1["R:5V"][1], WIRE_PWR)
    c.vcc(320, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:A0 (VRx)"], (345, u1["R:A0 (VRx)"][1]), (345, u2["L:VRx (HORZ)"][1]), u2["L:VRx (HORZ)"]], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (375, u2["L:GND"][1]), (375, yg)], WIRE_GND)
    c.dot(375, yg, WIRE_GND)
    x9, y9 = u1["R:D9~ (LED)"]
    c.resistor_h(x9, 540, y9, "R1", "220 Ω")
    c.wire(540, y9, 600, y9, WIRE_SIG)
    c.led_v(600, y9, yg, "D1", "PWM LED")
    c.wire(xg, yg, 600, yg, WIRE_GND)
    c.gnd(375, yg)
    c.note_box(40, 415, 502, 140, [
        "Sketch: projects/07-joystick-sound-relay (set MODE = Joystick).",
        "VRx outputs ~2.5V centered (ADC ~512); map(0..1023 -> 0..255) sets D9 PWM.",
        "VRy and SW button pins are optional for 2-axis / click extensions.",
    ])
    c.save(os.path.join(OUT, "12-joystick.png"))

    # 13 - Sound Sensor + 5V Relay (07-joystick-sound-relay SoundRelay)
    c = SchemCanvas("Kit 01-13 — Sound Sensor & 5V Relay Module", "KY-037 AO -> A1 | D8 -> 1-Ch Relay IN | D13 -> Status LED", "K1-13")
    u1 = c.ic_block(45, 75, 170, 315, "U1", "ARDUINO UNO R3", right_pins=["5V", "A1 (SOUND)", "D8 (RELAY)", "D13 (LED)", "GND"])
    u2 = c.ic_block(445, 75, 195, 120, "U2", "KY-037 SOUND", left_pins=["VCC", "AO (Analog)", "GND"])
    u3 = c.ic_block(445, 220, 195, 120, "K1", "5V RELAY (1-CH)", left_pins=["VCC", "IN", "GND"], right_pins=["COM", "NO"])
    c.polywire([u1["R:5V"], (295, u1["R:5V"][1]), (295, u2["L:VCC"][1]), u2["L:VCC"]], WIRE_PWR)
    c.polywire([(295, u1["R:5V"][1]), (295, u3["L:VCC"][1]), u3["L:VCC"]], WIRE_PWR)
    c.dot(295, u1["R:5V"][1], WIRE_PWR)
    c.vcc(295, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:A1 (SOUND)"], (330, u1["R:A1 (SOUND)"][1]), (330, u2["L:AO (Analog)"][1]), u2["L:AO (Analog)"]], WIRE_SIG)
    c.polywire([u1["R:D8 (RELAY)"], (355, u1["R:D8 (RELAY)"][1]), (355, u3["L:IN"][1]), u3["L:IN"]], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (385, u2["L:GND"][1]), (385, yg)], WIRE_GND)
    c.polywire([u3["L:GND"], (385, u3["L:GND"][1])], WIRE_GND)
    c.dot(385, u3["L:GND"][1], WIRE_GND)
    c.dot(385, yg, WIRE_GND)
    x13, y13 = u1["R:D13 (LED)"]
    c.resistor_h(x13, 690, y13, "R1", "220 Ω")
    c.wire(690, y13, 745, y13, WIRE_SIG)
    c.led_v(745, y13, yg, "D1", "Status LED")
    c.wire(xg, yg, 745, yg, WIRE_GND)
    c.gnd(385, yg)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/07-joystick-sound-relay (set MODE = SoundRelay).",
        "Sound peaks on A1 (> 512) energize relay K1 on D8 and mirror on D13 LED.",
        "Relay contacts (COM/NO) are galvanically isolated from Arduino 5V logic.",
    ])
    c.save(os.path.join(OUT, "13-sound-relay.png"))

    # 14 - Rain Sensor + I2C LCD1602 (08-lcd-sensors Rain)
    c = SchemCanvas("Kit 01-14 — Rain Sensor & I2C LCD1602", "A0 <- Water/Rain Sensor AO | A4 (SDA) & A5 (SCL) -> I2C LCD (0x27)", "K1-14")
    u1 = c.ic_block(45, 80, 170, 300, "U1", "ARDUINO UNO R3", right_pins=["5V", "A4 (SDA)", "A5 (SCL)", "A0 (RAIN)", "GND"])
    u2 = c.ic_block(475, 75, 225, 145, "LCD1", "LCD1602 I2C (0x27)", left_pins=["VCC", "SDA", "SCL", "GND"])
    u3 = c.ic_block(475, 245, 225, 125, "U2", "RAIN / WATER SENSOR", left_pins=["VCC", "AO / S", "GND"])
    c.polywire([u1["R:5V"], (295, u1["R:5V"][1]), (295, u2["L:VCC"][1]), u2["L:VCC"]], WIRE_PWR)
    c.polywire([(295, u1["R:5V"][1]), (295, u3["L:VCC"][1]), u3["L:VCC"]], WIRE_PWR)
    c.dot(295, u1["R:5V"][1], WIRE_PWR)
    c.vcc(295, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:A4 (SDA)"], (330, u1["R:A4 (SDA)"][1]), (330, u2["L:SDA"][1]), u2["L:SDA"]], WIRE_SIG)
    c.polywire([u1["R:A5 (SCL)"], (355, u1["R:A5 (SCL)"][1]), (355, u2["L:SCL"][1]), u2["L:SCL"]], WIRE_SIG)
    c.polywire([u1["R:A0 (RAIN)"], (380, u1["R:A0 (RAIN)"][1]), (380, u3["L:AO / S"][1]), u3["L:AO / S"]], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (410, u2["L:GND"][1]), (410, yg)], WIRE_GND)
    c.polywire([u3["L:GND"], (410, u3["L:GND"][1])], WIRE_GND)
    c.wire(xg, yg, 410, yg, WIRE_GND)
    c.dot(410, u3["L:GND"][1], WIRE_GND)
    c.dot(410, yg, WIRE_GND)
    c.gnd(410, yg)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/08-lcd-sensors (set MODE = Rain).",
        "I2C bus on Uno uses A4 (SDA) and A5 (SCL); try 0x3F if 0x27 stays blank.",
        "Moisture ADC (0..1023) is mapped to 0..100% and printed on the 16x2 LCD.",
    ])
    c.save(os.path.join(OUT, "14-rain-lcd.png"))

    # 15 - DS18B20 + I2C LCD + Alarm LED (08-lcd-sensors Ds18b20)
    c = SchemCanvas("Kit 01-15 — DS18B20 1-Wire Temp + I2C LCD + LED", "D2 (DQ + 4.7 kΩ Pull-Up) | A4/A5 I2C LCD | D13 Alarm LED (>30 °C)", "K1-15")
    u1 = c.ic_block(45, 75, 165, 315, "U1", "ARDUINO UNO R3", right_pins=["5V", "A4 (SDA)", "A5 (SCL)", "D2 (1-WIRE)", "D13 (LED)", "GND"])
    u2 = c.ic_block(495, 75, 225, 135, "LCD1", "LCD1602 I2C (0x27)", left_pins=["VCC", "SDA", "SCL", "GND"])
    u3 = c.ic_block(495, 230, 225, 115, "U2", "DS18B20 (TO-92)", left_pins=["VDD (+5V)", "DQ (Data)", "GND"])
    c.polywire([u1["R:5V"], (275, u1["R:5V"][1]), (275, u2["L:VCC"][1]), u2["L:VCC"]], WIRE_PWR)
    c.polywire([(275, u1["R:5V"][1]), (275, u3["L:VDD (+5V)"][1]), u3["L:VDD (+5V)"]], WIRE_PWR)
    c.dot(275, u1["R:5V"][1], WIRE_PWR)
    c.vcc(275, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:A4 (SDA)"], (305, u1["R:A4 (SDA)"][1]), (305, u2["L:SDA"][1]), u2["L:SDA"]], WIRE_SIG)
    c.polywire([u1["R:A5 (SCL)"], (325, u1["R:A5 (SCL)"][1]), (325, u2["L:SCL"][1]), u2["L:SCL"]], WIRE_SIG)
    xd2, yd2 = u1["R:D2 (1-WIRE)"]
    c.polywire([(xd2, yd2), (355, yd2), (355, u3["L:DQ (Data)"][1]), u3["L:DQ (Data)"]], WIRE_SIG)
    # Required 4.7k pull-up resistor between DQ and +5V
    c.vcc(425, 212, "+5V")
    c.resistor_v(425, 212, u3["L:DQ (Data)"][1], "R_PU", "4.7 kΩ")
    c.dot(425, u3["L:DQ (Data)"][1], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (385, u2["L:GND"][1]), (385, yg)], WIRE_GND)
    c.polywire([u3["L:GND"], (385, u3["L:GND"][1])], WIRE_GND)
    c.dot(385, u3["L:GND"][1], WIRE_GND)
    # Alarm LED on D13
    x13, y13 = u1["R:D13 (LED)"]
    c.resistor_h(x13, 620, y13, "R1", "220 Ω")
    c.wire(620, y13, 760, y13, WIRE_SIG)
    c.led_v(760, y13, yg, "D1", "Alarm LED")
    c.wire(xg, yg, 760, yg, WIRE_GND)
    c.dot(385, yg, WIRE_GND)
    c.gnd(385, yg)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/08-lcd-sensors (set MODE = Ds18b20).",
        "REQUIRED: R_PU = 4.7 kΩ pull-up between DS18B20 DQ and +5V for 1-Wire bus.",
        "Alarm LED on D13 lights when measured temperature exceeds 30 °C.",
    ])
    c.save(os.path.join(OUT, "15-ds18b20-lcd.png"))

    # 16 - DHT11 + I2C LCD (08-lcd-sensors Dht11)
    c = SchemCanvas("Kit 01-16 — DHT11 Humidity/Temp + I2C LCD", "D3 <- DHT11 DATA | A4 (SDA) & A5 (SCL) -> I2C LCD1602 (0x27)", "K1-16")
    u1 = c.ic_block(45, 80, 170, 300, "U1", "ARDUINO UNO R3", right_pins=["5V", "A4 (SDA)", "A5 (SCL)", "D3 (DHT11)", "GND"])
    u2 = c.ic_block(475, 75, 225, 145, "LCD1", "LCD1602 I2C (0x27)", left_pins=["VCC", "SDA", "SCL", "GND"])
    u3 = c.ic_block(475, 245, 225, 125, "U2", "DHT11 MODULE", left_pins=["VCC (+5V)", "DATA", "GND"])
    c.polywire([u1["R:5V"], (295, u1["R:5V"][1]), (295, u2["L:VCC"][1]), u2["L:VCC"]], WIRE_PWR)
    c.polywire([(295, u1["R:5V"][1]), (295, u3["L:VCC (+5V)"][1]), u3["L:VCC (+5V)"]], WIRE_PWR)
    c.dot(295, u1["R:5V"][1], WIRE_PWR)
    c.vcc(295, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:A4 (SDA)"], (330, u1["R:A4 (SDA)"][1]), (330, u2["L:SDA"][1]), u2["L:SDA"]], WIRE_SIG)
    c.polywire([u1["R:A5 (SCL)"], (355, u1["R:A5 (SCL)"][1]), (355, u2["L:SCL"][1]), u2["L:SCL"]], WIRE_SIG)
    c.polywire([u1["R:D3 (DHT11)"], (380, u1["R:D3 (DHT11)"][1]), (380, u3["L:DATA"][1]), u3["L:DATA"]], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (410, u2["L:GND"][1]), (410, yg)], WIRE_GND)
    c.polywire([u3["L:GND"], (410, u3["L:GND"][1])], WIRE_GND)
    c.wire(xg, yg, 410, yg, WIRE_GND)
    c.dot(410, u3["L:GND"][1], WIRE_GND)
    c.dot(410, yg, WIRE_GND)
    c.gnd(410, yg)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/08-lcd-sensors (set MODE = Dht11).",
        "DHT11 breakout PCB already includes its pull-up resistor on DATA.",
        "Wait at least 2 s between reads (DHT11 max sampling rate ~0.5–1 Hz).",
    ])
    c.save(os.path.join(OUT, "16-dht11-lcd.png"))

    # 17 - 4x4 Keypad + RGB Door Lock (09-keypad-door)
    c = SchemCanvas("Kit 01-17 — 4x4 Keypad & RGB Door Lock", "R1..R4 -> D4..D7 | C1..C4 -> D2,D3,D8,D12 | RGB -> D9,D10,D11", "K1-17")
    u1 = c.ic_block(45, 70, 175, 325, "U1", "ARDUINO UNO R3",
                    right_pins=["D4..D7 (R1..R4)", "D2,D3,D8,D12 (C1..4)", "D9~ (RED)", "D10~ (GREEN)", "D11~ (BLUE)", "GND"])
    u2 = c.ic_block(495, 70, 225, 115, "KB1", "4x4 MATRIX KEYPAD", left_pins=["ROWS R1..R4", "COLS C1..C4"])
    u3 = c.ic_block(495, 205, 225, 185, "D1", "RGB LED (CC)", left_pins=["R (Anode)", "G (Anode)", "B (Anode)", "COM (Cathode)"])
    c.polywire([u1["R:D4..D7 (R1..R4)"], (330, u1["R:D4..D7 (R1..R4)"][1]), (330, u2["L:ROWS R1..R4"][1]), u2["L:ROWS R1..R4"]], WIRE_SIG)
    c.polywire([u1["R:D2,D3,D8,D12 (C1..4)"], (355, u1["R:D2,D3,D8,D12 (C1..4)"][1]), (355, u2["L:COLS C1..C4"][1]), u2["L:COLS C1..C4"]], WIRE_SIG)
    for idx, (up, mp) in enumerate([("D9~ (RED)", "R (Anode)"), ("D10~ (GREEN)", "G (Anode)"), ("D11~ (BLUE)", "B (Anode)")]):
        x1, y1 = u1[f"R:{up}"]
        x2, y2 = u3[f"L:{mp}"]
        c.polywire([(x1, y1), (285, y1), (285, y2), (345, y2)], WIRE_SIG)
        c.resistor_h(345, x2, y2, f"R{idx+1}", "220 Ω")
    xg, yg = u1["R:GND"]
    c.polywire([(xg, yg), (370, yg), (370, u3["L:COM (Cathode)"][1]), u3["L:COM (Cathode)"]], WIRE_GND)
    c.dot(370, yg, WIRE_GND)
    c.gnd(370, yg)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/09-keypad-door (Keypad library, 8 pins for 16 keys).",
        "Rows R1..R4 = D4..D7; Cols C1..C4 = D2, D3, D8, D12; '*' clears, '#' submits.",
        "Common-cathode RGB shows Green (unlocked) or Red (denied) via 3x 220 Ω.",
    ])
    c.save(os.path.join(OUT, "17-keypad-rgb.png"))

    # 18 - RTC Alarm + LED (10-rtc-alarm: DS1307 I2C sketch + DS1302 kit note)
    c = SchemCanvas("Kit 01-18 — Real-Time Clock Alarm & LED", "A4 (SDA) & A5 (SCL) -> RTC Module (DS1307 Sketch) | D13 -> Alarm LED", "K1-18")
    u1 = c.ic_block(55, 85, 175, 290, "U1", "ARDUINO UNO R3", right_pins=["5V", "A4 (SDA)", "A5 (SCL)", "D13 (ALARM)", "GND"])
    u2 = c.ic_block(455, 80, 225, 175, "U2", "RTC MODULE (CR2032)", left_pins=["VCC (+5V)", "SDA (or DAT)", "SCL (or CLK)", "GND"])
    c.polywire([u1["R:5V"], (320, u1["R:5V"][1]), (320, u2["L:VCC (+5V)"][1]), u2["L:VCC (+5V)"]], WIRE_PWR)
    c.dot(320, u1["R:5V"][1], WIRE_PWR)
    c.vcc(320, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:A4 (SDA)"], (345, u1["R:A4 (SDA)"][1]), (345, u2["L:SDA (or DAT)"][1]), u2["L:SDA (or DAT)"]], WIRE_SIG)
    c.polywire([u1["R:A5 (SCL)"], (370, u1["R:A5 (SCL)"][1]), (370, u2["L:SCL (or CLK)"][1]), u2["L:SCL (or CLK)"]], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (395, u2["L:GND"][1]), (395, yg)], WIRE_GND)
    c.dot(395, yg, WIRE_GND)
    x13, y13 = u1["R:D13 (ALARM)"]
    c.resistor_h(x13, 550, y13, "R1", "220 Ω")
    c.wire(550, y13, 620, y13, WIRE_SIG)
    c.led_v(620, y13, yg, "D1", "Alarm LED")
    c.wire(xg, yg, 620, yg, WIRE_GND)
    c.gnd(395, yg)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/10-rtc-alarm uses I2C DS1307 (A4=SDA, A5=SCL).",
        "Kit DS1302 hardware uses 3-wire SPI-like bus (CLK, DAT, RST) — needs DS1302 lib.",
        "Fit CR2032 coin battery so clock keeps time across power resets.",
    ])
    c.save(os.path.join(OUT, "18-rtc-alarm.png"))

    # 19 - IR Remote + ULN2003 28BYJ-48 Stepper (11-ir-stepper)
    c = SchemCanvas("Kit 01-19 — IR Receiver & 28BYJ-48 Stepper Motor", "D3 <- VS1838B IR OUT | D4..D7 -> ULN2003 IN1..IN4 -> 28BYJ-48", "K1-19")
    u1 = c.ic_block(45, 75, 165, 315, "U1", "ARDUINO UNO R3", right_pins=["5V", "D3 (IR_PIN)", "D4..D7 (IN1..4)", "GND"])
    u2 = c.ic_block(390, 75, 195, 120, "IR1", "VS1838B IR RX", left_pins=["VCC (+5V)", "OUT (38 kHz)", "GND"])
    u3 = c.ic_block(390, 225, 195, 145, "U2", "ULN2003 DRIVER", left_pins=["5V / Vm", "IN1..IN4", "GND"], right_pins=["5-PIN JST"])
    m1 = c.ic_block(665, 240, 145, 110, "M1", "28BYJ-48 STEP", left_pins=["5V + 4 COILS"])
    c.polywire([u1["R:5V"], (275, u1["R:5V"][1]), (275, u2["L:VCC (+5V)"][1]), u2["L:VCC (+5V)"]], WIRE_PWR)
    c.polywire([(275, u1["R:5V"][1]), (275, u3["L:5V / Vm"][1]), u3["L:5V / Vm"]], WIRE_PWR)
    c.dot(275, u1["R:5V"][1], WIRE_PWR)
    c.vcc(275, u1["R:5V"][1], "+5V")
    c.polywire([u1["R:D3 (IR_PIN)"], (305, u1["R:D3 (IR_PIN)"][1]), (305, u2["L:OUT (38 kHz)"][1]), u2["L:OUT (38 kHz)"]], WIRE_SIG)
    c.polywire([u1["R:D4..D7 (IN1..4)"], (330, u1["R:D4..D7 (IN1..4)"][1]), (330, u3["L:IN1..IN4"][1]), u3["L:IN1..IN4"]], WIRE_SIG)
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (355, u2["L:GND"][1]), (355, yg)], WIRE_GND)
    c.polywire([u3["L:GND"], (355, u3["L:GND"][1])], WIRE_GND)
    c.wire(xg, yg, 355, yg, WIRE_GND)
    c.dot(355, u3["L:GND"][1], WIRE_GND)
    c.dot(355, yg, WIRE_GND)
    c.gnd(355, yg)
    c.wire(*u3["R:5-PIN JST"], *m1["L:5V + 4 COILS"], WIRE_SIG)
    c.note_box(40, 420, 502, 135, [
        "Sketch: projects/11-ir-stepper (IRremote + built-in Stepper library).",
        "IN1..IN4 connect to D4..D7; keyed 5-pin JST plug joins ULN2003 to 28BYJ-48.",
        "Share common GND across Uno, VS1838B receiver, and ULN2003 driver.",
    ])
    c.save(os.path.join(OUT, "19-ir-stepper.png"))

    # 20 - RFID RC522 + SG90 Servo (12-rfid-servo)
    c = SchemCanvas("Kit 01-20 — RFID-RC522 (SPI) & SG90 Servo Lock", "3.3V RC522 (D10..D13, D8) | 5V SG90 Servo Signal on D9", "K1-20")
    u1 = c.ic_block(45, 65, 175, 340, "U1", "ARDUINO UNO R3",
                    right_pins=["3.3V", "D10 (SS)", "D13 (SCK)", "D11 (MOSI)", "D12 (MISO)", "D8 (RST)", "5V", "D9~ (SERVO)", "GND"])
    u2 = c.ic_block(475, 65, 235, 225, "U2", "RFID-RC522 (3.3V!)",
                    left_pins=["3.3V (NOT 5V!)", "SDA / SS", "SCK", "MOSI", "MISO", "RST", "GND"])
    u3 = c.ic_block(475, 305, 235, 100, "M1", "SG90 MICRO SERVO",
                    left_pins=["V+ (+5V Red)", "SIG (Orange)", "GND (Brown)"])
    for up, mp, col, bx in [
        ("3.3V", "3.3V (NOT 5V!)", WIRE_PWR, 285),
        ("D10 (SS)", "SDA / SS", WIRE_SIG, 305),
        ("D13 (SCK)", "SCK", WIRE_SIG, 320),
        ("D11 (MOSI)", "MOSI", WIRE_SIG, 335),
        ("D12 (MISO)", "MISO", WIRE_SIG, 350),
        ("D8 (RST)", "RST", WIRE_SIG, 365),
        ("5V", "V+ (+5V Red)", WIRE_PWR, 385),
        ("D9~ (SERVO)", "SIG (Orange)", WIRE_SIG, 405),
    ]:
        x1, y1 = u1[f"R:{up}"]
        x2, y2 = u2[f"L:{mp}"] if mp in [k[2:] for k in u2 if k.startswith("L:")] else u3[f"L:{mp}"]
        c.polywire([(x1, y1), (bx, y1), (bx, y2), (x2, y2)], col)
    c.dot(285, u1["R:3.3V"][1], WIRE_PWR)
    c.vcc(285, u1["R:3.3V"][1], "+3.3V")
    xg, yg = u1["R:GND"]
    c.polywire([u2["L:GND"], (430, u2["L:GND"][1]), (430, yg)], WIRE_GND)
    c.polywire([u3["L:GND (Brown)"], (430, u3["L:GND (Brown)"][1])], WIRE_GND)
    c.wire(xg, yg, 430, yg, WIRE_GND)
    c.dot(430, u3["L:GND (Brown)"][1], WIRE_GND)
    c.dot(430, yg, WIRE_GND)
    c.gnd(430, yg)
    c.note_box(40, 425, 502, 130, [
        "Sketch: projects/12-rfid-servo (MFRC522 + Servo libraries).",
        "CRITICAL: Power RC522 ONLY from 3.3V — 5V on VCC permanently damages it!",
        "SG90 servo uses 5V rail (external 5V recommended under load) and PWM on D9.",
    ])
    c.save(os.path.join(OUT, "20-rfid-servo.png"))


def main() -> None:
    for lang in ("en", "pl"):
        build_component_schematics(lang)
        build_kit03_schematics(lang)
    build_kit01_schematics()

    print(f"Component EN PNG: {len([f for f in os.listdir(COMP_PNG_EN) if f.endswith('.png')])} -> {COMP_PNG_EN}/")
    print(f"Component PL PNG: {len([f for f in os.listdir(COMP_PNG_PL) if f.endswith('.png')])} -> {COMP_PNG_PL}/")
    print(f"Kit 01 EN PNG:    {len([f for f in os.listdir(KIT1_PNG_EN) if f.endswith('.png')])} -> {KIT1_PNG_EN}/")
    print(f"Kit 03 EN PNG:    {len([f for f in os.listdir(KIT3_PNG_EN) if f.endswith('.png')])} -> {KIT3_PNG_EN}/")
    print(f"Kit 03 PL PNG:    {len([f for f in os.listdir(KIT3_PNG_PL) if f.endswith('.png')])} -> {KIT3_PNG_PL}/")


if __name__ == "__main__":
    main()
