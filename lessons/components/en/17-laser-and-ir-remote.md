# Lesson 17 — Laser Diode Module & IR Remote Control (TX / RX)

| Field | Value |
|-------|-------|
| **Stage** | Outputs |
| **Status** | Ready |
| **Parts focus** | `laser-module`, `ir-transmitter`, `ir-receiver`, `ir-remote` |

## Component visual preview

| <img src="../../../inventory/images/laser-module.jpg" width="110" alt="laser-module" /> | <img src="../../../inventory/images/ir-transmitter.jpg" width="110" alt="ir-transmitter" /> | <img src="../../../inventory/images/ir-receiver.jpg" width="110" alt="ir-receiver" /> | <img src="../../../inventory/images/ir-remote.jpg" width="110" alt="ir-remote" /> |
|:---:|:---:|:---:|:---:|
| `laser-module` | `ir-transmitter` | `ir-receiver` | `ir-remote` |

## Goal

Decode 38 kHz infrared remote control buttons (`ir-remote` → `ir-receiver`), understand how `ir-transmitter` sends modulated 940 nm IR bursts, safely drive the 650 nm `laser-module` (including eye safety!), and build an IR-controlled laser / LED switch on Arduino Uno.

## Success criteria

- [ ] You understand why `ir-receiver` (VS1838B/TSOP) expects a **38 kHz modulated** IR signal (not steady DC IR light) so room lamps don't jam it.
- [ ] Every button press on `ir-remote` prints its decoded NEC `command` hex code in Serial Monitor (`IRremote` v4+ API).
- [ ] Pressing a button on the remote cleanly toggles `laser-module` on `D9` (aimed safely at a matte wall/paper target).

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/ir-receiver.jpg" width="48" alt="ir-receiver" /> | 1 | IR receiver module (38 kHz) | `ir-receiver` |
| <img src="../../../inventory/images/ir-remote.jpg" width="48" alt="ir-remote" /> | 1 | IR remote control *(remove plastic battery pull-tab first!)* | `ir-remote` |
| <img src="../../../inventory/images/laser-module.jpg" width="48" alt="laser-module" /> | 1 | 650 nm red laser emitter module (`S`, `mid`, `−`) | `laser-module` |
| <img src="../../../inventory/images/ir-transmitter.jpg" width="48" alt="ir-transmitter" /> | 1 | *(Optional)* IR transmitter LED module | `ir-transmitter` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [01 — Breadboard, LED & resistor](01-breadboard-led-resistor.md)

## Concepts

### The four optical parts in this lesson

| `parts.yaml` id | Pins / Type | How it works |
|-----------------|-------------|--------------|
| `ir-receiver` | 3 pins (`S`/OUT, `+`/5V, `−`/GND — **verify silkscreen!**) | Built-in 38 kHz bandpass filter + demodulator. Outputs clean digital pulses to Arduino (`D2`). |
| `ir-remote` | Handset (CR2025 coin cell) | Sends **NEC protocol** packets (address + 8-bit `command` code, e.g. `0x45`, `0x1C`). |
| `laser-module` | 3 pins (`S` = +5V signal, middle = unused/NC, `−` = GND) | 650 nm red diode (~25–30 mA with built-in SMD resistor). `HIGH` = ON, `LOW` = OFF. |
| `ir-transmitter` | 3 pins (`S`, `mid`, `−`) | Bare 940 nm IR LED — invisible to human eyes (visible as faint purple glow through a phone camera!). Needs `IrSender.begin(3)` to modulate at 38 kHz. |

- **Library note (`IRremote` v4.x):** install **IRremote** by Armin Joachimsmeyer via Arduino Library Manager. Modern v4+ uses `IrReceiver.begin(PIN)` and `IrReceiver.decodedIRData.command` (older tutorials using `results.value` are deprecated!).

## Wiring

![IR Receiver, Remote & Laser Module Wiring Schematic](../images/wiring/17-laser-and-ir-remote.svg)

| Arduino Uno | Module | Notes |
|-------------|--------|-------|
| `5V` | `ir-receiver` `VCC` (`+`) | Check silkscreen (`−` / `+` / `S` order varies!) |
| `GND` | `ir-receiver` `GND` (`−`) + `laser-module` `−` | Shared ground |
| `D2` | `ir-receiver` `S` / `OUT` | Decoded 38 kHz data pin |
| `D9` | `laser-module` `S` | Laser ON/OFF (or test with LED + 220 Ω first!) |
| `D3` *(optional)* | `ir-transmitter` `S` | Optional 38 kHz TX pin |

## Electrical schematic

![Electrical schematic — Lesson 17 — Laser Diode Module & IR Remote Control (TX / RX)](../images/schematics/17-laser-and-ir-remote.png)

## Minimal sketch (IR remote decodes & toggles laser)

```cpp
// Lesson 17 - Decode ir-remote (D2) and toggle laser-module (D9)
// Requires Library Manager: "IRremote" (v4.x by Armin Joachimsmeyer)
#include <IRremote.hpp>

constexpr uint8_t IR_RX_PIN = 2;
constexpr uint8_t LASER_PIN = 9;

bool laserOn = false;

void setup() {
  Serial.begin(9600);
  pinMode(LASER_PIN, OUTPUT);
  digitalWrite(LASER_PIN, LOW);

  IrReceiver.begin(IR_RX_PIN, ENABLE_LED_FEEDBACK);
  Serial.println("Aim ir-remote at ir-receiver and press any key...");
}

void loop() {
  if (IrReceiver.decode()) {
    // Ignore repeat frames while holding a key down
    if (!(IrReceiver.decodedIRData.flags & IRDATA_FLAGS_IS_REPEAT)) {
      uint16_t cmd = IrReceiver.decodedIRData.command;
      Serial.print("IR Command = 0x");
      Serial.println(cmd, HEX);

      // Toggle laser on any valid non-zero command (or filter e.g. if (cmd == 0x1C))
      if (cmd != 0) {
        laserOn = !laserOn;
        digitalWrite(LASER_PIN, laserOn ? HIGH : LOW);
        Serial.println(laserOn ? "  -> LASER ON" : "  -> LASER OFF");
      }
    }
    IrReceiver.resume(); // Ready for next packet
  }
}
```

## Common mistakes

- **Reversed `ir-receiver` pinout:** KY-022 boards and bare VS1838B domes differ — wiring `5V` and `GND` backwards overheats the dome fast! Always follow the silkscreen `−` / `S` labels.
- **Forgetting to pull the clear plastic tab** out of the bottom of `ir-remote` (battery is disconnected until removed!).
- **Missing `IrReceiver.resume()`:** without it, only the very first button press is ever received!

## Verify

1. Point `ir-remote` at `ir-receiver` and press buttons `1`, `2`, `OK` → Serial Monitor prints unique hex `Command` codes.
2. Each press cleanly toggles the laser dot on a matte target.
3. Optional: pair `laser-module` with `photoresistor` (Lesson 21) to build a laser tripwire alarm!

## Next

1. [18 — 1-digit & 4-digit 7-segment displays](18-seven-segment-displays.md) — numeric LED displays.

---

### Safety

**LASER EYE SAFETY:** Never look directly into `laser-module`, never aim it at people, pets, or mirrors/shiny surfaces. Always point it toward a matte paper/wall target and disconnect power when adjusting breadboard wires.

### See also

Optional: [projects/11-ir-stepper](../../../projects/11-ir-stepper/).

---

**Also available in:** [Polski](../pl/17-laser-and-ir-remote.md)
