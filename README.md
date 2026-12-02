# Embedded Hub

Monorepo for embedded firmware projects: Arduino Uno today, ESP32 and robotics later.

## Workflow

1. Edit source in **Cursor** (or any editor).
2. Open the project sketch folder in **Arduino IDE** (`File → Open`).
3. Select board and serial port, then **Upload**.

## Notes site

Browse the inventory, lessons, and projects as a bilingual site (English `/en/`, Polish `/pl/`):

```bash
cd site
npm install
npm run dev
```

Kit 01 and the project write-ups are English. On the Polish site those pages fall back to the English text. Details: [site/README.md](site/README.md).

## Project layout

All firmware lives under `projects/`. Each project uses this naming pattern:

```
projects/NN-kebab-name/
```

- `NN` — two-digit ordinal (`00`, `01`, `02`, …)
- `kebab-name` — short descriptive slug

Every project should contain:

- `NN-name.ino` — main sketch (folder name must match `.ino` filename for Arduino IDE)
- `README.md` — quick start and upload instructions
- `docs/` — detailed documentation in Markdown

See [`.cursor/README.md`](.cursor/README.md) for AI agent rules and skills used in this repo.

## Parts inventory

List hardware you own in [`inventory/`](inventory/) ([`parts.yaml`](inventory/parts.yaml)) so the agent can suggest realistic next projects. Follow the [lessons/](lessons/) tracks for kit-based curricula.

## Circuit diagrams and simulation

| Tool | Guide | Role in this repo |
|------|-------|-------------------|
| **Wokwi** | [WOKWI.md](WOKWI.md) | Primary — `diagram.json` + simulation in Cursor |
| **Fritzing** | [FRITZING.md](FRITZING.md) | Optional — breadboard/PCB diagrams (`.fzz`) |

## Projects

| Preview | # | Name | Board | Description |
|---------|---|------|-------|-------------|
| <img src="projects/00-blink/schematics/preview.png" width="200" alt="00-blink" /> | 00 | [00-blink](projects/00-blink/) | Arduino Uno | Built-in LED blink — first template project |
| <img src="projects/01-led-buttons/schematics/preview.png" width="200" alt="01-led-buttons" /> | 01 | [01-led-buttons](projects/01-led-buttons/) | Arduino Uno | External LED blink or two-button on/off control |
| <img src="projects/02-rgb-led/schematics/preview.png" width="200" alt="02-rgb-led" /> | 02 | [02-rgb-led](projects/02-rgb-led/) | Arduino Uno | RGB LED color mixing with PWM |
| <img src="projects/03-buzzer/schematics/preview.png" width="200" alt="03-buzzer" /> | 03 | [03-buzzer](projects/03-buzzer/) | Arduino Uno | Active or passive buzzer beeps and tone scale |
| <img src="projects/04-shift-register/schematics/preview.png" width="200" alt="04-shift-register" /> | 04 | [04-shift-register](projects/04-shift-register/) | Arduino Uno | 74HC595 LED chase, 7-segment, or light bar |
| <img src="projects/05-four-digit-7seg/schematics/preview.png" width="200" alt="05-four-digit-7seg" /> | 05 | [05-four-digit-7seg](projects/05-four-digit-7seg/) | Arduino Uno | 4-digit 7-segment via 74HC595 ([L9](lessons/kit-01-uno/09-74hc595-4digit-7seg.md)) |
| <img src="projects/06-proximity-alarms/schematics/preview.png" width="200" alt="06-proximity-alarms" /> | 06 | [06-proximity-alarms](projects/06-proximity-alarms/) | Arduino Uno | Tilt or ultrasonic proximity alarm ([L10–11](lessons/kit-01-uno/10-tilt-sensor.md)) |
| <img src="projects/07-joystick-sound-relay/schematics/preview.png" width="200" alt="07-joystick-sound-relay" /> | 07 | [07-joystick-sound-relay](projects/07-joystick-sound-relay/) | Arduino Uno | Joystick dimming or sound relay ([L12–13](lessons/kit-01-uno/12-joystick.md)) |
| <img src="projects/08-lcd-sensors/schematics/preview.png" width="200" alt="08-lcd-sensors" /> | 08 | [08-lcd-sensors](projects/08-lcd-sensors/) | Arduino Uno | I2C LCD with rain, DS18B20, or DHT11 ([L14–16](lessons/kit-01-uno/14-rain-lcd.md)) |
| <img src="projects/09-keypad-door/schematics/preview.png" width="200" alt="09-keypad-door" /> | 09 | [09-keypad-door](projects/09-keypad-door/) | Arduino Uno | Keypad passcode + RGB feedback ([L17](lessons/kit-01-uno/17-keypad-rgb.md)) |
| <img src="projects/10-rtc-alarm/schematics/preview.png" width="200" alt="10-rtc-alarm" /> | 10 | [10-rtc-alarm](projects/10-rtc-alarm/) | Arduino Uno | DS1302 scheduled LED alarm ([L18](lessons/kit-01-uno/18-rtc-alarm.md)) |
| <img src="projects/11-ir-stepper/schematics/preview.png" width="200" alt="11-ir-stepper" /> | 11 | [11-ir-stepper](projects/11-ir-stepper/) | Arduino Uno | IR remote stepper control ([L19](lessons/kit-01-uno/19-ir-stepper.md)) |
| <img src="projects/12-rfid-servo/schematics/preview.png" width="200" alt="12-rfid-servo" /> | 12 | [12-rfid-servo](projects/12-rfid-servo/) | Arduino Uno | RFID tag positions servo ([L20](lessons/kit-01-uno/20-rfid-servo.md)) |

Full curriculum: [lessons/kit-01-uno/](lessons/kit-01-uno/).

Preview images are generated locally — use the **`wokwi-preview`** skill or `npm run capture-preview:all` (see [WOKWI.md](WOKWI.md)).

## Optional folders (add when needed)

| Path | Purpose |
|------|---------|
| [`lessons/`](lessons/) | Kit lesson tracks (TENSTAR manual, etc.) |
| [`inventory/`](inventory/) | Parts you own — project ideas and learning path |
| `diagram.json`, `wokwi.toml` | Wokwi circuit + simulation ([WOKWI.md](WOKWI.md)) |
| `schematics/preview.png` | Wokwi simulation teaser (generate with `wokwi-preview` skill) |
| `lib/` | Vendored Arduino libraries |
| `photos/` | Build and breadboard photos |
| `docs/troubleshooting.md` | Upload/runtime issue notes |
| `docs/changelog.md` | Firmware version history |
