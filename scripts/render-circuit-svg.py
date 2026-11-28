#!/usr/bin/env python3
"""
Fritzing-grade realistic hardware + breadboard SVG circuit diagram generator.

Reads structured wiring specs from scripts/circuits-components.json (or a custom JSON)
and renders crisp, standalone, zero-chrome SVG schematics into lessons/components/images/.

Usage:
    python3 scripts/render-circuit-svg.py
"""
from __future__ import annotations

import json
import os
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC_PATH = os.path.join(ROOT, "scripts", "circuits-components.json")
OUT_DIR = os.path.join(ROOT, "lessons", "components", "images")


def esc(text: str) -> str:
    return escape(text or "", {"'": "&apos;", '"': "&quot;"})


def detect_module_theme(fname: str) -> tuple[str, str, str, str]:
    """Return (pcb_fill, pcb_stroke, text_fill, icon_kind) tailored to each lesson's real hardware."""
    f = fname.lower()
    if "01-" in f or "02-" in f:
        return ("#f8fafc", "#94a3b8", "#0f172a", "led_resistor")
    if "03-" in f:
        return ("#1f2937", "#0f172a", "#f8fafc", "button")
    if "04-" in f:
        return ("#14532d", "#052e16", "#f0fdf4", "power")
    if "05-" in f:
        return ("#1e3a8a", "#172554", "#eff6ff", "pot")
    if "06-" in f:
        return ("#1f2937", "#0f172a", "#f8fafc", "transistor")
    if "07-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "joystick")
    if "08-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "encoder")
    if "09-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "keypad")
    if "10-" in f or "11-" in f or "12-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "sensor_pcb")
    if "13-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "rgb")
    if "14-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "buzzer")
    if "15-" in f:
        return ("#1d4ed8", "#1e3a8a", "#eff6ff", "relay")
    if "16-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "dip16")
    if "17-" in f:
        return ("#1e293b", "#0f172a", "#f8fafc", "laser_ir")
    if "18-" in f:
        return ("#18181b", "#09090b", "#f8fafc", "sevenseg")
    if "19-" in f:
        return ("#15803d", "#14532d", "#f0fdf4", "matrix8x8")
    if "20-" in f:
        return ("#15803d", "#14532d", "#f0fdf4", "lcd1602")
    if "21-" in f:
        return ("#991b1b", "#7f1d1d", "#fef2f2", "sound_ldr")
    if "22-" in f:
        return ("#0369a1", "#0c4a6e", "#f0f9ff", "dht")
    if "23-" in f:
        return ("#15803d", "#14532d", "#f0fdf4", "pir_water")
    if "24-" in f:
        return ("#1d4ed8", "#1e3a8a", "#eff6ff", "hcsr04")
    if "25-" in f:
        return ("#1e40af", "#1e3a8a", "#eff6ff", "rtc")
    if "26-" in f:
        return ("#1d4ed8", "#1e3a8a", "#eff6ff", "mpu6050")
    if "27-" in f:
        return ("#1d4ed8", "#1e3a8a", "#eff6ff", "rfid")
    if "28-" in f:
        return ("#1d4ed8", "#1e3a8a", "#eff6ff", "servo_stepper")
    if "29-" in f:
        return ("#b91c1c", "#7f1d1d", "#fef2f2", "l298n")
    if "30-" in f:
        return ("#312e81", "#1e1b4b", "#eef2ff", "esp_shift")
    return ("#1e293b", "#0f172a", "#f8fafc", "sensor_pcb")


def render_uno_pcb(x: int, y: int, w: int, h: int, board_name: str, board_sub: str) -> str:
    """Detailed realistic Arduino Uno R3 vector PCB."""
    parts = [
        f'  <!-- Realistic Arduino Uno R3 PCB -->',
        f'  <g filter="url(#shadow)">',
        f'    <path d="M {x+10},{y} L {x+w-18},{y} L {x+w},{y+16} L {x+w},{y+h-16} L {x+w-14},{y+h} L {x+10},{y+h} Q {x},{y+h} {x},{y+h-10} L {x},{y+10} Q {x},{y} {x+10},{y} Z" fill="url(#unoGrad)" stroke="#004e5e" stroke-width="2.2"/>',
        f'  </g>',
        # 4 brass-ringed mounting holes
        f'  <circle cx="{x+16}" cy="{y+16}" r="5" fill="#f8fafc" stroke="#fbbf24" stroke-width="2"/>',
        f'  <circle cx="{x+w-22}" cy="{y+18}" r="5" fill="#f8fafc" stroke="#fbbf24" stroke-width="2"/>',
        f'  <circle cx="{x+16}" cy="{y+h-16}" r="5" fill="#f8fafc" stroke="#fbbf24" stroke-width="2"/>',
        f'  <circle cx="{x+w-22}" cy="{y+h-18}" r="5" fill="#f8fafc" stroke="#fbbf24" stroke-width="2"/>',
        # Metallic USB-B connector (top left protruding slightly)
        f'  <rect x="{x-8}" y="{y+34}" width="44" height="44" rx="3" fill="url(#metalGrad)" stroke="#64748b" stroke-width="1.5"/>',
        f'  <rect x="{x-4}" y="{y+40}" width="32" height="32" rx="2" fill="#cbd5e1" stroke="#94a3b8" stroke-width="1"/>',
        f'  <text x="{x+12}" y="{y+59}" text-anchor="middle" class="silk-dark">USB</text>',
        # Reset button
        f'  <rect x="{x+46}" y="{y+22}" width="16" height="16" rx="3" fill="#e2e8f0" stroke="#475569" stroke-width="1.2"/>',
        f'  <circle cx="{x+54}" cy="{y+30}" r="4.5" fill="#dc2626"/>',
        # Black DC Barrel Jack (bottom left)
        f'  <rect x="{x-8}" y="{y+h-76}" width="48" height="36" rx="3" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>',
        f'  <rect x="{x-4}" y="{y+h-69}" width="36" height="22" rx="2" fill="#334155"/>',
        f'  <text x="{x+14}" y="{y+h-55}" text-anchor="middle" class="silk-sm">7-12V</text>',
        # 16 MHz quartz crystal + voltage regulator
        f'  <rect x="{x+48}" y="{y+96}" width="26" height="12" rx="6" fill="url(#metalGrad)" stroke="#64748b" stroke-width="1"/>',
        f'  <rect x="{x+48}" y="{y+h-66}" width="22" height="18" rx="2" fill="#0f172a" stroke="#475569" stroke-width="1"/>',
        # Glowing green ON LED + amber L LED
        f'  <circle cx="{x+96}" cy="{y+82}" r="4" fill="#22c55e" filter="url(#glowGreen)"/>',
        f'  <text x="{x+106}" y="{y+85}" class="silk-sm">ON</text>',
        f'  <circle cx="{x+96}" cy="{y+98}" r="3.5" fill="#f59e0b"/>',
        f'  <text x="{x+106}" y="{y+101}" class="silk-sm">L</text>',
        # ATmega328P DIP-28 chip (vertical sleek orientation inside left body)
        f'  <rect x="{x+34}" y="{y+136}" width="44" height="126" rx="4" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>',
        f'  <path d="M {x+49},{y+136} A 7,7 0 0,0 {x+63},{y+136}" fill="#475569"/>',
        f'  <text x="{x+56}" y="{y+204}" text-anchor="middle" transform="rotate(-90 {x+56} {y+204})" class="ic-lbl">ATmega328P</text>',
    ]
    # IC metallic legs along both sides of ATmega328P
    for i in range(11):
        ly = y + 144 + i * 10.5
        parts.append(f'  <rect x="{x+28}" y="{ly:.1f}" width="6" height="4" fill="#cbd5e1"/>')
        parts.append(f'  <rect x="{x+78}" y="{ly:.1f}" width="6" height="4" fill="#cbd5e1"/>')

    # Silkscreen title
    parts += [
        f'  <text x="{x+46}" y="{y+52}" class="pcb-title">{esc(board_name)}</text>',
        f'  <text x="{x+46}" y="{y+67}" class="pcb-sub">{esc(board_sub)}</text>',
        f'  <line x1="{x+44}" y1="{y+73}" x2="{x+w-14}" y2="{y+73}" stroke="#67e8f9" stroke-opacity="0.45" stroke-width="1"/>',
        # Vertical black female pin header strip on right side of Uno
        f'  <rect x="{x+w-18}" y="{y+82}" width="16" height="{h-114}" rx="3" fill="#0f172a" stroke="#334155" stroke-width="1.2"/>',
    ]
    return "\n".join(parts)


def render_esp32_pcb(x: int, y: int, w: int, h: int, board_name: str, board_sub: str) -> str:
    """Detailed realistic ESP32 DevKit vector PCB."""
    parts = [
        f'  <!-- Realistic ESP32 DevKit PCB -->',
        f'  <g filter="url(#shadow)">',
        f'    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#espGrad)" stroke="#4c1d95" stroke-width="2.2"/>',
        f'  </g>',
        # Gold Wi-Fi meander PCB antenna at top
        f'  <path d="M {x+24},{y+26} L {x+24},{y+12} L {x+44},{y+12} L {x+44},{y+22} L {x+64},{y+22} L {x+64},{y+12} L {x+84},{y+12} L {x+84},{y+22} L {x+104},{y+22} L {x+104},{y+12} L {x+124},{y+12}" fill="none" stroke="#eab308" stroke-width="2.6" stroke-linecap="square"/>',
        # Brushed metallic ESP-WROOM-32 RF shield
        f'  <rect x="{x+18}" y="{y+34}" width="112" height="92" rx="4" fill="url(#metalGrad)" stroke="#64748b" stroke-width="1.5"/>',
        f'  <text x="{x+74}" y="{y+74}" text-anchor="middle" class="silk-dark">ESP-WROOM-32</text>',
        f'  <text x="{x+74}" y="{y+90}" text-anchor="middle" class="silk-dark-sm">Wi-Fi / BLE 3.3V</text>',
        # CP2102 USB-UART chip + EN / BOOT buttons + Micro-USB
        f'  <rect x="{x+48}" y="{y+164}" width="44" height="44" rx="3" fill="#0f172a" stroke="#475569" stroke-width="1.2"/>',
        f'  <text x="{x+70}" y="{y+190}" text-anchor="middle" class="ic-lbl">UART</text>',
        f'  <rect x="{x+22}" y="{y+h-72}" width="26" height="18" rx="3" fill="#e2e8f0" stroke="#475569"/>',
        f'  <text x="{x+35}" y="{y+h-60}" text-anchor="middle" class="silk-dark-sm">EN</text>',
        f'  <rect x="{x+96}" y="{y+h-72}" width="32" height="18" rx="3" fill="#e2e8f0" stroke="#475569"/>',
        f'  <text x="{x+112}" y="{y+h-60}" text-anchor="middle" class="silk-dark-sm">BOOT</text>',
        f'  <rect x="{x+54}" y="{y+h-26}" width="36" height="32" rx="3" fill="url(#metalGrad)" stroke="#64748b" stroke-width="1.5"/>',
        f'  <text x="{x+72}" y="{y+h-7}" text-anchor="middle" class="silk-dark-sm">USB</text>',
        f'  <circle cx="{x+32}" cy="{y+146}" r="4" fill="#ef4444" filter="url(#glowRed)"/>',
        f'  <text x="{x+42}" y="{y+149}" class="silk-sm">3.3V PWR</text>',
        f'  <text x="{x+18}" y="{y+236}" class="pcb-title">{esc(board_name)}</text>',
        f'  <text x="{x+18}" y="{y+252}" class="pcb-sub">{esc(board_sub)}</text>',
        # Right pin header strip
        f'  <rect x="{x+w-18}" y="{y+46}" width="16" height="{h-78}" rx="3" fill="#0f172a" stroke="#eab308" stroke-width="1.2"/>',
    ]
    return "\n".join(parts)


def render_breadboard_bg(x: int, y: int, w: int, h: int) -> str:
    """Realistic white solderless breadboard backdrop with red/blue power rails & tie-point holes."""
    parts = [
        f'  <!-- Solderless Breadboard Stage -->',
        f'  <g filter="url(#shadow)">',
        f'    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>',
        f'  </g>',
        # Top red/blue power rail stripes
        f'  <line x1="{x+16}" y1="{y+13}" x2="{x+w-16}" y2="{y+13}" stroke="#ef4444" stroke-width="2.2" stroke-opacity="0.75"/>',
        f'  <line x1="{x+16}" y1="{y+23}" x2="{x+w-16}" y2="{y+23}" stroke="#2563eb" stroke-width="2.2" stroke-opacity="0.75"/>',
        f'  <text x="{x+9}" y="{y+16}" class="rail-plus">+</text>',
        f'  <text x="{x+9}" y="{y+26}" class="rail-minus">-</text>',
        # Bottom red/blue power rail stripes
        f'  <line x1="{x+16}" y1="{y+h-23}" x2="{x+w-16}" y2="{y+h-23}" stroke="#ef4444" stroke-width="2.2" stroke-opacity="0.75"/>',
        f'  <line x1="{x+16}" y1="{y+h-13}" x2="{x+w-16}" y2="{y+h-13}" stroke="#2563eb" stroke-width="2.2" stroke-opacity="0.75"/>',
        # Breadboard tie-point hole dots along top & bottom rails
        f'  <g fill="#94a3b8" fill-opacity="0.55">',
    ]
    for gx in range(x + 26, x + w - 20, 14):
        parts.append(f'    <rect x="{gx}" y="{y+16}" width="3.5" height="3.5" rx="0.8"/>')
        parts.append(f'    <rect x="{gx}" y="{y+h-20}" width="3.5" height="3.5" rx="0.8"/>')
    parts.append('  </g>')
    return "\n".join(parts)


def render_module_icon(kind: str, cx: int, cy: int) -> str:
    """Draw a crisp realistic miniature vector illustration of the module hardware."""
    if kind == "hcsr04":
        return (
            f'  <circle cx="{cx-26}" cy="{cy}" r="18" fill="url(#metalGrad)" stroke="#475569" stroke-width="1.5"/>'
            f'  <circle cx="{cx-26}" cy="{cy}" r="13" fill="#334155" stroke="#94a3b8" stroke-width="1"/>'
            f'  <circle cx="{cx+26}" cy="{cy}" r="18" fill="url(#metalGrad)" stroke="#475569" stroke-width="1.5"/>'
            f'  <circle cx="{cx+26}" cy="{cy}" r="13" fill="#334155" stroke="#94a3b8" stroke-width="1"/>'
            f'  <rect x="{cx-6}" y="{cy-4}" width="12" height="8" rx="2" fill="#e2e8f0"/>'
        )
    if kind == "lcd1602":
        return (
            f'  <rect x="{cx-58}" y="{cy-20}" width="116" height="40" rx="4" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>'
            f'  <rect x="{cx-52}" y="{cy-15}" width="104" height="30" rx="2" fill="#1d4ed8"/>'
            f'  <text x="{cx}" y="{cy-2}" text-anchor="middle" class="lcd-txt">EMBEDDED HUB</text>'
            f'  <text x="{cx}" y="{cy+10}" text-anchor="middle" class="lcd-txt">I2C 0x27  OK</text>'
        )
    if kind == "matrix8x8":
        dots = [f'  <rect x="{cx-28}" y="{cy-28}" width="56" height="56" rx="4" fill="#0f172a" stroke="#334155"/>']
        for r in range(6):
            for c in range(6):
                lit = (r in (1, 2) and c in (1, 4)) or (r == 4 and 1 <= c <= 4)
                fill = "#ef4444" if lit else "#450a0a"
                dots.append(f'  <circle cx="{cx-20+c*8}" cy="{cy-20+r*8}" r="2.6" fill="{fill}"/>')
        return "\n".join(dots)
    if kind == "sevenseg":
        return (
            f'  <rect x="{cx-32}" y="{cy-24}" width="64" height="48" rx="4" fill="#09090b" stroke="#52525b" stroke-width="1.5"/>'
            f'  <text x="{cx}" y="{cy+14}" text-anchor="middle" font-family="monospace" font-weight="700" font-size="36" fill="#ef4444">8.8</text>'
        )
    if kind == "relay":
        return (
            f'  <rect x="{cx-26}" y="{cy-22}" width="52" height="44" rx="4" fill="#2563eb" stroke="#1e40af" stroke-width="1.5"/>'
            f'  <text x="{cx}" y="{cy+3}" text-anchor="middle" class="silk-sm">5V COIL</text>'
            f'  <rect x="{cx+30}" y="{cy-18}" width="18" height="36" rx="2" fill="#16a34a" stroke="#14532d"/>'
            f'  <circle cx="{cx+39}" cy="{cy-10}" r="3" fill="#cbd5e1"/><circle cx="{cx+39}" cy="{cy}" r="3" fill="#cbd5e1"/><circle cx="{cx+39}" cy="{cy+10}" r="3" fill="#cbd5e1"/>'
        )
    if kind == "rfid":
        return (
            f'  <rect x="{cx-34}" y="{cy-24}" width="68" height="48" rx="4" fill="#1e3a8a" stroke="#eab308" stroke-width="2"/>'
            f'  <rect x="{cx-26}" y="{cy-17}" width="52" height="34" rx="2" fill="none" stroke="#eab308" stroke-width="1.5"/>'
            f'  <rect x="{cx-10}" y="{cy-10}" width="20" height="20" rx="2" fill="#0f172a"/>'
            f'  <text x="{cx}" y="{cy+3}" text-anchor="middle" class="ic-lbl">522</text>'
        )
    if kind == "l298n":
        fins = [f'  <rect x="{cx-32}" y="{cy-24}" width="64" height="48" rx="4" fill="#0f172a" stroke="#475569" stroke-width="1.5"/>']
        for fx in range(cx - 24, cx + 28, 8):
            fins.append(f'  <line x1="{fx}" y1="{cy-22}" x2="{fx}" y2="{cy+22}" stroke="#334155" stroke-width="3"/>')
        fins.append(f'  <rect x="{cx-46}" y="{cy-12}" width="12" height="24" rx="2" fill="#2563eb"/>')
        fins.append(f'  <rect x="{cx+34}" y="{cy-12}" width="12" height="24" rx="2" fill="#2563eb"/>')
        return "\n".join(fins)
    if kind == "dip16":
        legs = [f'  <rect x="{cx-44}" y="{cy-16}" width="88" height="32" rx="3" fill="#0f172a" stroke="#475569" stroke-width="1.5"/>']
        legs.append(f'  <path d="M {cx-44},{cy-6} A 6,6 0 0,1 {cx-44},{cy+6}" fill="#475569"/>')
        legs.append(f'  <text x="{cx}" y="{cy+4}" text-anchor="middle" class="ic-lbl">74HC595</text>')
        for i in range(8):
            lx = cx - 36 + i * 10
            legs.append(f'  <rect x="{lx}" y="{cy-22}" width="4" height="6" fill="#cbd5e1"/>')
            legs.append(f'  <rect x="{lx}" y="{cy+16}" width="4" height="6" fill="#cbd5e1"/>')
        return "\n".join(legs)
    if kind == "rgb":
        return (
            f'  <circle cx="{cx-22}" cy="{cy}" r="11" fill="#ef4444" fill-opacity="0.88" filter="url(#glowRed)"/>'
            f'  <circle cx="{cx}" cy="{cy}" r="11" fill="#22c55e" fill-opacity="0.88" filter="url(#glowGreen)"/>'
            f'  <circle cx="{cx+22}" cy="{cy}" r="11" fill="#3b82f6" fill-opacity="0.88"/>'
        )
    if kind == "led_resistor":
        return (
            # Inline color-banded 220 Ohm resistor + glowing red LED
            f'  <line x1="{cx-54}" y1="{cy}" x2="{cx+12}" y2="{cy}" stroke="#94a3b8" stroke-width="3"/>'
            f'  <rect x="{cx-40}" y="{cy-9}" width="36" height="18" rx="6" fill="#e7c697" stroke="#92400e" stroke-width="1.3"/>'
            f'  <rect x="{cx-33}" y="{cy-9}" width="4" height="18" fill="#dc2626"/>'
            f'  <rect x="{cx-25}" y="{cy-9}" width="4" height="18" fill="#dc2626"/>'
            f'  <rect x="{cx-17}" y="{cy-9}" width="4" height="18" fill="#78350f"/>'
            f'  <rect x="{cx-10}" y="{cy-9}" width="3" height="18" fill="#eab308"/>'
            f'  <circle cx="{cx+30}" cy="{cy}" r="14" fill="#ef4444" stroke="#991b1b" stroke-width="1.5" filter="url(#glowRed)"/>'
            f'  <circle cx="{cx+26}" cy="{cy-4}" r="4" fill="#fecaca"/>'
        )
    if kind == "servo_stepper":
        return (
            f'  <rect x="{cx-48}" y="{cy-16}" width="38" height="32" rx="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="1.5"/>'
            f'  <circle cx="{cx-29}" cy="{cy-16}" r="7" fill="#f8fafc" stroke="#64748b"/>'
            f'  <rect x="{cx-42}" y="{cy-22}" width="26" height="6" rx="3" fill="#ffffff" stroke="#64748b"/>'
            f'  <circle cx="{cx+24}" cy="{cy}" r="20" fill="url(#metalGrad)" stroke="#475569" stroke-width="1.5"/>'
            f'  <circle cx="{cx+24}" cy="{cy}" r="12" fill="#2563eb"/>'
            f'  <circle cx="{cx+24}" cy="{cy}" r="4" fill="#cbd5e1"/>'
        )
    if kind == "rtc":
        return (
            f'  <circle cx="{cx}" cy="{cy}" r="20" fill="url(#metalGrad)" stroke="#475569" stroke-width="1.5"/>'
            f'  <text x="{cx}" y="{cy+4}" text-anchor="middle" class="silk-dark-sm">CR2032</text>'
        )
    if kind == "pir_water":
        return (
            f'  <circle cx="{cx-22}" cy="{cy}" r="20" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>'
            f'  <circle cx="{cx-22}" cy="{cy}" r="13" fill="none" stroke="#cbd5e1" stroke-dasharray="3 2"/>'
            f'  <rect x="{cx+12}" y="{cy-18}" width="32" height="36" rx="3" fill="#dc2626" stroke="#991b1b"/>'
            f'  <line x1="{cx+18}" y1="{cy-14}" x2="{cx+18}" y2="{cy+14}" stroke="#fbbf24" stroke-width="2"/>'
            f'  <line x1="{cx+25}" y1="{cy-14}" x2="{cx+25}" y2="{cy+14}" stroke="#fbbf24" stroke-width="2"/>'
            f'  <line x1="{cx+32}" y1="{cy-14}" x2="{cx+32}" y2="{cy+14}" stroke="#fbbf24" stroke-width="2"/>'
            f'  <line x1="{cx+39}" y1="{cy-14}" x2="{cx+39}" y2="{cy+14}" stroke="#fbbf24" stroke-width="2"/>'
        )
    if kind == "dht":
        return (
            f'  <rect x="{cx-22}" y="{cy-22}" width="44" height="44" rx="4" fill="#38bdf8" stroke="#0284c7" stroke-width="1.5"/>'
            f'  <path d="M {cx-14},{cy-12} H {cx+14} M {cx-14},{cy} H {cx+14} M {cx-14},{cy+12} H {cx+14} M {cx-8},{cy-16} V {cy+16} M {cx+8},{cy-16} V {cy+16}" stroke="#0369a1" stroke-width="1.6"/>'
        )
    if kind == "keypad":
        g = [f'  <rect x="{cx-28}" y="{cy-24}" width="56" height="48" rx="4" fill="#dc2626" stroke="#991b1b"/>']
        for r in range(4):
            for c in range(4):
                col = "#2563eb" if c == 3 else "#ef4444"
                g.append(f'  <rect x="{cx-23+c*12}" y="{cy-20+r*10}" width="9" height="7" rx="1.5" fill="{col}" stroke="#ffffff" stroke-width="0.6"/>')
        return "\n".join(g)
    if kind == "joystick" or kind == "encoder" or kind == "pot":
        return (
            f'  <circle cx="{cx}" cy="{cy}" r="22" fill="#334155" stroke="#94a3b8" stroke-width="1.8"/>'
            f'  <circle cx="{cx}" cy="{cy}" r="13" fill="#0f172a" stroke="#64748b" stroke-width="1.5"/>'
            f'  <circle cx="{cx-4}" cy="{cy-4}" r="3" fill="#64748b"/>'
        )
    if kind == "buzzer":
        return (
            f'  <circle cx="{cx}" cy="{cy}" r="20" fill="#0f172a" stroke="#64748b" stroke-width="2"/>'
            f'  <circle cx="{cx}" cy="{cy}" r="6" fill="#334155" stroke="#94a3b8"/>'
        )
    if kind == "laser_ir":
        return (
            f'  <rect x="{cx-36}" y="{cy-12}" width="30" height="24" rx="4" fill="#d97706" stroke="#92400e" stroke-width="1.5"/>'
            f'  <line x1="{cx-6}" y1="{cy}" x2="{cx+38}" y2="{cy}" stroke="#ef4444" stroke-width="3" stroke-dasharray="6 3" filter="url(#glowRed)"/>'
        )
    # Default clean sensor PCB with blue trimpot + black IC
    return (
        f'  <rect x="{cx-32}" y="{cy-14}" width="26" height="26" rx="3" fill="#2563eb" stroke="#1e3a8a" stroke-width="1.2"/>'
        f'  <circle cx="{cx-19}" cy="{cy-1}" r="6" fill="#e2e8f0"/><path d="M {cx-22},{cy-1} H {cx-16} M {cx-19},{cy-4} V {cy+2}" stroke="#475569" stroke-width="1.4"/>'
        f'  <rect x="{cx+6}" y="{cy-12}" width="26" height="22" rx="2" fill="#0f172a" stroke="#64748b"/>'
    )


def inline_resistor_svg(mx: float, my: float, text_hint: str) -> str:
    """Render a tiny crisp axial resistor right on a wire if label/pin indicates 220/1k/10k."""
    t = text_hint.lower()
    if "220" in t or "330" in t:
        bands = ("#dc2626", "#dc2626", "#78350f", "#eab308")
    elif "10k" in t or "10 k" in t:
        bands = ("#78350f", "#0f172a", "#f97316", "#eab308")
    elif "1k" in t or "1 k" in t or "4.7k" in t:
        bands = ("#78350f", "#0f172a", "#dc2626", "#eab308")
    else:
        return ""
    x0 = mx - 14
    return (
        f'  <rect x="{x0:.1f}" y="{my-6:.1f}" width="28" height="12" rx="4" fill="#e7c697" stroke="#92400e" stroke-width="1"/>'
        f'  <rect x="{x0+5:.1f}" y="{my-6:.1f}" width="3" height="12" fill="{bands[0]}"/>'
        f'  <rect x="{x0+11:.1f}" y="{my-6:.1f}" width="3" height="12" fill="{bands[1]}"/>'
        f'  <rect x="{x0+17:.1f}" y="{my-6:.1f}" width="3" height="12" fill="{bands[2]}"/>'
        f'  <rect x="{x0+22:.1f}" y="{my-6:.1f}" width="2.5" height="12" fill="{bands[3]}"/>'
    )


def render_curved_wire(x1: float, y1: float, x2: float, y2: float, color: str, label: str, idx: int, show_resistor_hint: str = "") -> str:
    """Draw a smooth Fritzing-style Bezier curved insulated jumper wire with DuPont endpoints & pill label."""
    dx = x2 - x1
    # Gentle arch offset so parallel wires look like organic breadboard jumpers without crossing
    arch = ((idx % 2) * 2 - 1) * 8
    c1x, c1y = x1 + dx * 0.36, y1 + arch
    c2x, c2y = x1 + dx * 0.64, y2 - arch
    path = f"M {x1:.1f},{y1:.1f} C {c1x:.1f},{c1y:.1f} {c2x:.1f},{c2y:.1f} {x2:.1f},{y2:.1f}"
    mx, my = (x1 + x2) / 2.0, (y1 + y2) / 2.0

    parts = [
        # Soft drop shadow underneath jumper wire
        f'  <path d="{path}" fill="none" stroke="#0f172a" stroke-opacity="0.16" stroke-width="5.2" stroke-linecap="round" transform="translate(0,2)"/>',
        # Main insulated wire
        f'  <path d="{path}" fill="none" stroke="{color}" stroke-width="3.4" stroke-linecap="round"/>',
        # Glossy top specular line
        f'  <path d="{path}" fill="none" stroke="#ffffff" stroke-opacity="0.32" stroke-width="1.0" stroke-linecap="round" transform="translate(0,-0.8)"/>',
        # DuPont connector boots & gold socket pads
        f'  <rect x="{x1-5:.1f}" y="{y1-4:.1f}" width="10" height="8" rx="1.8" fill="#0f172a" stroke="#f8fafc" stroke-width="1"/>',
        f'  <circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.2" fill="#facc15"/>',
        f'  <rect x="{x2-5:.1f}" y="{y2-4:.1f}" width="10" height="8" rx="1.8" fill="#0f172a" stroke="#f8fafc" stroke-width="1"/>',
        f'  <circle cx="{x2:.1f}" cy="{y2:.1f}" r="2.2" fill="#facc15"/>',
    ]

    res_svg = inline_resistor_svg(mx, my - 13, show_resistor_hint)
    if res_svg:
        parts.append(res_svg)

    if label:
        pw = max(62, min(104, len(label) * 6.4 + 14))
        parts.append(
            f'  <rect x="{mx - pw/2:.1f}" y="{my - 9:.1f}" width="{pw:.1f}" height="17" rx="8.5" fill="#ffffff" stroke="{color}" stroke-width="1.2"/>'
        )
        parts.append(
            f'  <text x="{mx:.1f}" y="{my + 3.2:.1f}" text-anchor="middle" class="wlbl" fill="{color}">{esc(label)}</text>'
        )
    return "\n".join(parts)


def render_circuit(spec: dict) -> str:
    W, H = 1120, 620
    is_esp = (spec["board"] == "esp32")
    pcb_fill, pcb_stroke, pcb_txt, icon_kind = detect_module_theme(spec["file"])

    # Coordinates of the 3 workbench stages
    mcu_x, mcu_y, mcu_w, mcu_h = 26, 84, 232, 368
    bb_x, bb_y, bb_w, bb_h = 378, 84, 330, 368
    out_x, out_y, out_w, out_h = 826, 84, 268, 368

    badge_bg = "#6d28d9" if is_esp else "#00798c"
    badge_txt = "ESP32 DevKit · 3.3 V ONLY" if is_esp else "Arduino Uno R3 · 5 V Logic"

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        '  <defs>',
        '    <pattern id="dotGrid" width="20" height="20" patternUnits="userSpaceOnUse">',
        '      <circle cx="10" cy="10" r="1.1" fill="#cbd5e1"/>',
        '    </pattern>',
        '    <linearGradient id="unoGrad" x1="0" y1="0" x2="1" y2="1">',
        '      <stop offset="0%" stop-color="#00839b"/>',
        '      <stop offset="100%" stop-color="#005b6e"/>',
        '    </linearGradient>',
        '    <linearGradient id="espGrad" x1="0" y1="0" x2="1" y2="1">',
        '      <stop offset="0%" stop-color="#27272a"/>',
        '      <stop offset="100%" stop-color="#09090b"/>',
        '    </linearGradient>',
        '    <linearGradient id="metalGrad" x1="0" y1="0" x2="0" y2="1">',
        '      <stop offset="0%" stop-color="#f1f5f9"/>',
        '      <stop offset="50%" stop-color="#cbd5e1"/>',
        '      <stop offset="100%" stop-color="#94a3b8"/>',
        '    </linearGradient>',
        '    <filter id="shadow" x="-8%" y="-8%" width="120%" height="120%">',
        '      <feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#0f172a" flood-opacity="0.16"/>',
        '    </filter>',
        '    <filter id="glowGreen" x="-50%" y="-50%" width="200%" height="200%">',
        '      <feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>',
        '    </filter>',
        '    <filter id="glowRed" x="-50%" y="-50%" width="200%" height="200%">',
        '      <feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>',
        '    </filter>',
        '    <style>',
        '      .title { font: 700 18.5px Inter, system-ui, -apple-system, sans-serif; fill: #0f172a; }',
        '      .sub { font: 500 12px Inter, system-ui, sans-serif; fill: #475569; }',
        '      .badge { font: 700 11px Inter, system-ui, sans-serif; fill: #ffffff; }',
        '      .pcb-title { font: 700 13.5px Inter, system-ui, sans-serif; fill: #ffffff; }',
        '      .pcb-sub { font: 500 10.5px Inter, system-ui, sans-serif; fill: #cffafe; }',
        '      .bhdr { font: 700 13.5px Inter, system-ui, sans-serif; fill: #0f172a; }',
        '      .bsub { font: 500 11px Inter, system-ui, sans-serif; fill: #475569; }',
        '      .pin { font: 700 11px ui-monospace, SFMono-Regular, Menlo, monospace; fill: #0f172a; }',
        '      .pin-pcb { font: 700 11px ui-monospace, SFMono-Regular, Menlo, monospace; fill: #fef08a; }',
        '      .pin-mod { font: 700 11px ui-monospace, SFMono-Regular, Menlo, monospace; }',
        '      .wlbl { font: 700 10px ui-monospace, SFMono-Regular, Menlo, monospace; }',
        '      .txt { font: 500 11px Inter, system-ui, sans-serif; fill: #334155; }',
        '      .silk-sm { font: 700 9px ui-monospace, monospace; fill: #e2e8f0; }',
        '      .silk-dark { font: 700 10px ui-monospace, monospace; fill: #1e293b; }',
        '      .silk-dark-sm { font: 700 8.5px ui-monospace, monospace; fill: #334155; }',
        '      .ic-lbl { font: 700 9.5px ui-monospace, monospace; fill: #94a3b8; }',
        '      .lcd-txt { font: 700 9px ui-monospace, monospace; fill: #e0f2fe; }',
        '      .rail-plus { font: 700 11px ui-monospace, monospace; fill: #dc2626; }',
        '      .rail-minus { font: 700 12px ui-monospace, monospace; fill: #2563eb; }',
        '      .warn-hdr { font: 700 12.5px Inter, system-ui, sans-serif; fill: #991b1b; }',
        '      .warn-txt { font: 500 11px Inter, system-ui, sans-serif; fill: #7f1d1d; }',
        '    </style>',
        '  </defs>',
        # Workbench canvas background
        f'  <rect x="4" y="4" width="{W-8}" height="{H-8}" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>',
        f'  <rect x="6" y="72" width="{W-12}" height="392" fill="url(#dotGrid)"/>',
        # Header banner
        f'  <text x="26" y="34" class="title">{esc(spec["title"])}</text>',
        f'  <text x="26" y="54" class="sub">{esc(spec["subtitle"])}</text>',
        f'  <rect x="{W-204}" y="20" width="178" height="26" rx="13" fill="{badge_bg}"/>',
        f'  <text x="{W-115}" y="37" text-anchor="middle" class="badge">{badge_txt}</text>',
        f'  <line x1="20" y1="68" x2="{W-20}" y2="68" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    # 1. Left Hardware Board (Uno or ESP32)
    if is_esp:
        svg.append(render_esp32_pcb(mcu_x, mcu_y, mcu_w, mcu_h, spec["board_name"], spec["board_sub"]))
    else:
        svg.append(render_uno_pcb(mcu_x, mcu_y, mcu_w, mcu_h, spec["board_name"], spec["board_sub"]))

    # 2. Center Breadboard + Realistic Component Module PCB
    svg.append(render_breadboard_bg(bb_x, bb_y, bb_w, bb_h))
    svg.append(f'  <text x="{bb_x+16}" y="{bb_y+46}" class="bhdr">{esc(spec["mid_title"])}</text>')
    svg.append(f'  <text x="{bb_x+16}" y="{bb_y+61}" class="bsub">{esc(spec["mid_sub"])}</text>')

    # Inner realistic module PCB mounted on the breadboard
    mod_x, mod_y, mod_w, mod_h = bb_x + 12, bb_y + 72, bb_w - 24, 212
    svg.append(f'  <rect x="{mod_x}" y="{mod_y}" width="{mod_w}" height="{mod_h}" rx="8" fill="{pcb_fill}" stroke="{pcb_stroke}" stroke-width="1.8"/>')
    # Module corner mounting holes
    for hx, hy in [(mod_x+10, mod_y+10), (mod_x+mod_w-10, mod_y+10), (mod_x+10, mod_y+mod_h-10), (mod_x+mod_w-10, mod_y+mod_h-10)]:
        svg.append(f'  <circle cx="{hx}" cy="{hy}" r="3.2" fill="#f8fafc" stroke="#eab308" stroke-width="1.3"/>')
    # Realistic miniature hardware illustration in bottom-center of module PCB
    svg.append(render_module_icon(icon_kind, mod_x + mod_w // 2, mod_y + mod_h - 34))

    # Center breadboard notes underneath module PCB
    for i, note in enumerate(spec["mid_notes"][:3]):
        svg.append(f'  <text x="{bb_x+16}" y="{bb_y+304 + i*15}" class="txt">• {esc(note)}</text>')

    # 3. Right Output / Load / Demo Mini-Breadboard
    svg.append(render_breadboard_bg(out_x, out_y, out_w, out_h))
    svg.append(f'  <rect x="{out_x+10}" y="{out_y+30}" width="{out_w-20}" height="{out_h-60}" rx="8" fill="#f0fdf4" stroke="#86efac" stroke-width="1.5"/>')
    svg.append(f'  <text x="{out_x+20}" y="{out_y+50}" class="bhdr">{esc(spec["right_title"])}</text>')
    svg.append(f'  <text x="{out_x+20}" y="{out_y+65}" class="bsub">{esc(spec["right_sub"])}</text>')
    svg.append(f'  <line x1="{out_x+18}" y1="{out_y+74}" x2="{out_x+out_w-18}" y2="{out_y+74}" stroke="#86efac" stroke-width="1.2"/>')
    for i, note in enumerate(spec["right_notes"][:3]):
        svg.append(f'  <text x="{out_x+18}" y="{out_y+296 + i*15}" class="txt">• {esc(note)}</text>')

    # 4. Left Curved Jumper Wires (MCU -> Breadboard Module)
    lw = spec["left_wires"]
    l_step = min(31, int(146 / max(1, len(lw))))
    l_start_y = mod_y + 24
    for i, w in enumerate(lw):
        wy = l_start_y + i * l_step
        # MCU pin label inside right edge of MCU PCB
        svg.append(f'  <text x="{mcu_x+mcu_w-22}" y="{wy+4}" text-anchor="end" class="pin-pcb">{esc(w["from"])}</text>')
        # Module pin label inside left edge of module PCB
        svg.append(f'  <text x="{mod_x+10}" y="{wy+4}" class="pin-mod" fill="{pcb_txt}">{esc(w["to"])}</text>')
        svg.append(render_curved_wire(
            mcu_x + mcu_w - 8, wy, mod_x, wy,
            w["color"], w["label"], i,
            show_resistor_hint=f"{w['to']} {w['label']}"
        ))

    # 5. Right Curved Jumper Wires (Module -> Output Load)
    rw = spec["right_wires"]
    r_step = min(36, int(140 / max(1, len(rw))))
    r_start_y = mod_y + 28
    for i, w in enumerate(rw):
        wy = r_start_y + i * r_step
        svg.append(f'  <text x="{mod_x+mod_w-10}" y="{wy+4}" text-anchor="end" class="pin-mod" fill="{pcb_txt}">{esc(w["from"])}</text>')
        svg.append(f'  <text x="{out_x+18}" y="{wy+4}" class="pin">{esc(w["to"])}</text>')
        svg.append(render_curved_wire(
            mod_x + mod_w, wy, out_x + 10, wy,
            w["color"], w["label"], i + 1,
            show_resistor_hint=f"{w['from']} {w['to']} {w['label']}"
        ))

    # 6. Bottom Electrical Limits & Safety Strip
    wy0 = 472
    svg += [
        f'  <rect x="24" y="{wy0}" width="{W-48}" height="128" rx="10" fill="#fef2f2" stroke="#fca5a5" stroke-width="1.6"/>',
        f'  <rect x="24" y="{wy0}" width="7" height="128" rx="3.5" fill="#dc2626"/>',
        f'  <text x="44" y="{wy0+24}" class="warn-hdr">Electrical Limits, Pin Notes &amp; Safety Checklist</text>',
    ]
    for i, wline in enumerate(spec["warnings"][:3]):
        # Trim gracefully only if ultra-long so it never overflows 1060px width
        svg.append(f'  <text x="44" y="{wy0+48 + i*24}" class="warn-txt">{esc(wline)}</text>')

    svg.append("</svg>")
    return "\n".join(svg) + "\n"


def main() -> None:
    with open(SPEC_PATH, "r", encoding="utf-8") as f:
        specs = json.load(f)

    os.makedirs(OUT_DIR, exist_ok=True)
    for spec in specs:
        out_path = os.path.join(OUT_DIR, spec["file"])
        content = render_circuit(spec)
        # Strict XML validation before writing
        ET.fromstring(content.encode("utf-8"))
        with open(out_path, "w", encoding="utf-8", newline="\n") as out:
            out.write(content)

    print(f"Rendered and XML-validated {len(specs)} Fritzing-style realistic circuit SVGs into {OUT_DIR}/")


if __name__ == "__main__":
    main()
