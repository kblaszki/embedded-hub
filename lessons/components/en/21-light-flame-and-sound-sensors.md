# Lesson 21 — Light (LDR), Flame & Sound Sensors

| Field | Value |
|-------|-------|
| **Stage** | Sensors |
| **Status** | Ready |
| **Parts focus** | `photoresistor`, `resistor-10k`, `flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity` |

## Component visual preview

| <img src="../../../inventory/images/photoresistor.jpg" width="110" alt="photoresistor" /> | <img src="../../../inventory/images/resistor-10k.jpg" width="110" alt="resistor-10k" /> | <img src="../../../inventory/images/flame-sensor.jpg" width="110" alt="flame-sensor" /> | <img src="../../../inventory/images/sound-sensor.jpg" width="110" alt="sound-sensor" /> | <img src="../../../inventory/images/sound-microphone.jpg" width="110" alt="sound-microphone" /> | <img src="../../../inventory/images/mic-sensitivity.jpg" width="110" alt="mic-sensitivity" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `photoresistor` | `resistor-10k` | `flame-sensor` | `sound-sensor` | `sound-microphone` | `mic-sensitivity` |

## Goal

Understand how **voltage dividers** (bare `photoresistor` + `resistor-10k`) and **LM393 dual-output (`AO` + `DO`) sensor boards** (`flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity`) work, tune onboard threshold trimpots cleanly, and build a light / clap / flame alarm with LED (`D8`) and buzzer (`D9`) on Arduino Uno.

## Success criteria

- [ ] You can build a 10 kΩ voltage divider (`5V → LDR → A0 → 10 kΩ → GND`) for a bare `photoresistor` and understand why `analogRead(A0)` rises in bright light and falls in the dark.
- [ ] You understand the difference between `AO` (raw analog waveform/level) and `DO` (LM393 comparator digital trigger tuned by the blue trimpot).
- [ ] Covering the LDR, clapping near the mic, or bringing an IR remote/lighter near `flame-sensor` cleanly triggers `D8` LED + `D9` buzzer.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/photoresistor.jpg" width="48" alt="photoresistor" /> <img src="../../../inventory/images/resistor-10k.jpg" width="48" alt="resistor-10k" /> | 1 | Photoresistor (LDR) + 10 kΩ resistor *(for divider demo)* | `photoresistor`, `resistor-10k` |
| <img src="../../../inventory/images/flame-sensor.jpg" width="48" alt="flame-sensor" /> <img src="../../../inventory/images/sound-sensor.jpg" width="48" alt="sound-sensor" /> | 1 | *(Or swap in)* Flame / sound / microphone sensor board | `flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor + active buzzer | `led-5mm`, `resistor-220`, `buzzer-active` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)
- [14 — Active & passive buzzers](14-buzzers-active-and-passive.md)

## Concepts

### All 6 environmental sensor parts in this lesson

| `parts.yaml` id | Output type | How it reacts |
|-----------------|-------------|---------------|
| `photoresistor` + `resistor-10k` | Analog voltage divider → `A0` | Resistance drops from ~1 MΩ (dark) to ~1 kΩ (bright). With `5V → LDR → A0 → 10k → GND`, **bright = high `A0` (~800–980)**, **dark = low `A0` (~50–250)**. *(Swap LDR & 10k if you want dark = high!)* |
| `flame-sensor` | `AO` + `DO` (black IR photodiode, 760–1100 nm) | Detects **infrared light from open flames** (and also responds to sunlight & IR remotes!). Typically `AO` **drops** and `DO` goes `HIGH`/`LOW` when flame is present. |
| `sound-sensor` / `sound-microphone` | `AO` + `DO` (electret mic capsule + LM393) | `AO` outputs tiny acoustic voltage swings around mid-scale (~512); `DO` pulses briefly on sharp sounds (clap/snap) when louder than the blue trimpot threshold. |
| `mic-sensitivity` (KY-037) | `AO` + `DO` (larger high-gain electret mic) | More sensitive version of `sound-microphone` (detects softer voices/claps farther away). **Tip:** clap pulses last only ~5–20 ms, so **never put `delay(500)`** inside your clap-detection loop! |

## Wiring

![Light, Flame & Sound Sensor Wiring Schematic](../images/wiring/21-light-flame-and-sound-sensors.jpg)

| Arduino Uno | Sensor / Output | Notes |
|-------------|-----------------|-------|
| `5V` | Sensor `VCC` *(or top leg of bare `photoresistor`)* | 5 V reference |
| `GND` | Sensor `GND` *(or bottom leg of `resistor-10k`)* | Shared ground |
| `A0` | Sensor `AO` *(or midpoint between `photoresistor` and `resistor-10k`)* | Analog level `0–1023` |
| `D2` | Sensor `DO` *(on 4-pin LM393 modules)* | Digital threshold trigger |
| `D8` | `220 Ω` → LED anode → `GND` | Visual alert |
| `D9` | `buzzer-active` `+` → `GND` | Audible alert |

## Electrical schematic

![Electrical schematic — Lesson 21 — Light (LDR), Flame & Sound Sensors](../images/schematics/21-light-flame-and-sound-sensors.png)

## Minimal sketch (works for LDR divider, flame, AND clap/sound modules!)

```cpp
// Lesson 21 - Read AO (A0) + DO (D2) with non-blocking alert on LED (D8) & Buzzer (D9)
constexpr uint8_t AO_PIN  = A0;
constexpr uint8_t DO_PIN  = 2;
constexpr uint8_t LED_PIN = 8;
constexpr uint8_t BUZ_PIN = 9;

// Mode: 0 = LDR darkness alarm (AO < 350), 1 = LM393 DO trigger (sound/flame)
constexpr uint8_t MODE = 0;

unsigned long lastPrintMs = 0;
unsigned long alertUntilMs = 0;

void setup() {
  Serial.begin(9600);
  pinMode(DO_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZ_PIN, OUTPUT);
}

void loop() {
  int ao = analogRead(AO_PIN);
  int d0 = digitalRead(DO_PIN);
  unsigned long now = millis();

  // Trigger alert without blocking so brief sound claps are never missed!
  bool triggered = (MODE == 0) ? (ao < 350) : (d0 == HIGH);
  if (triggered) {
    alertUntilMs = now + 250; // Latch alert visible/audible for 250 ms
  }

  bool alertOn = (now < alertUntilMs);
  digitalWrite(LED_PIN, alertOn ? HIGH : LOW);
  digitalWrite(BUZ_PIN, alertOn ? HIGH : LOW);

  if (now - lastPrintMs >= 200) {
    lastPrintMs = now;
    Serial.print("AO="); Serial.print(ao);
    Serial.print(" | DO="); Serial.println(d0);
  }
}
```

## Common mistakes

- **Wiring a bare `photoresistor` straight between `5V` and `A0` with no 10 kΩ pull-down resistor:** `A0` stays pinned near `1023` forever! A resistive sensor ALWAYS needs a second resistor to form a voltage divider.
- **Expecting `sound-microphone` to stay `HIGH` while you talk:** audio is a fast AC wave — turn the blue trimpot slowly until the onboard `DO` LED sits *just* OFF in a quiet room, then clap!
- **Using `flame-sensor` as a real smoke/fire safety detector:** it only sees line-of-sight IR light (and triggers on sunlight/incandescent bulbs) — educational demos only!

## Verify

1. With `MODE = 0` and LDR divider: cover the LDR with your finger → `AO` drops below `350`, `D8` LED + `D9` buzzer turn ON!
2. Swap in `sound-sensor` or `flame-sensor`, set `MODE = 1`, tune the blue trimpot until idle `DO` LED is barely off, then clap or point an IR remote → triggers cleanly!

## Next

1. [22 — Temperature & humidity sensors (NTC, LM35, DS18B20, DHT)](22-temperature-and-humidity-sensors.md) — thermal and climate sensing.

---

### See also

Optional: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/) and [projects/07-joystick-sound-relay](../../../projects/07-joystick-sound-relay/).

---

**Also available in:** [Polski](../pl/21-light-flame-and-sound-sensors.md)
