# Lesson 22 — Temperature & Humidity Sensors (NTC, LM35, DS18B20, DHT)

| Field | Value |
|-------|-------|
| **Stage** | Sensors |
| **Status** | Ready |
| **Parts focus** | `thermistor-10k`, `lm35`, `temp-sensor-module`, `ds18b20`, `dht-temp-humidity` |

## Component visual preview

| <img src="../../../inventory/images/thermistor-10k.jpg" width="110" alt="thermistor-10k" /> | <img src="../../../inventory/images/lm35.jpg" width="110" alt="lm35" /> | <img src="../../../inventory/images/temp-sensor-module.jpg" width="110" alt="temp-sensor-module" /> | <img src="../../../inventory/images/ds18b20.jpg" width="110" alt="ds18b20" /> | <img src="../../../inventory/images/dht-temp-humidity.jpg" width="110" alt="dht-temp-humidity" /> |
|:---:|:---:|:---:|:---:|:---:|
| `thermistor-10k` | `lm35` | `temp-sensor-module` | `ds18b20` | `dht-temp-humidity` |

## Goal

Compare all **five** temperature/humidity sensors in your inventory across three completely different interfaces — **Analog voltage** (`lm35`, `thermistor-10k`, `temp-sensor-module`), **1-Wire digital** (`ds18b20`), and **single-wire DHT protocol** (`dht-temp-humidity`) — avoid the classic backwards-LM35 burnout, and build a live °C / %RH monitor with a high-temperature LED alert (`D8`) on Arduino Uno.

## Success criteria

- [ ] You check the flat-face pinout of `lm35` (`Left = 5V`, `Middle = VOUT`, `Right = GND`) before applying power so it never overheats.
- [ ] You understand why `ds18b20` needs a **4.7 kΩ pull-up resistor** from `DQ` to `5V` (when bare) and outputs factory-calibrated ±0.5 °C digital data.
- [ ] You can read live temperature (and humidity on `dht-temp-humidity`) cleanly in Serial Monitor and trigger an alert LED on `D8` above 28 °C.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/lm35.jpg" width="48" alt="lm35" /> <img src="../../../inventory/images/thermistor-10k.jpg" width="48" alt="thermistor-10k" /> | 1 | Any one (or more) temperature/humidity sensor from your kit | `lm35`, `thermistor-10k` (+ `resistor-10k`), `temp-sensor-module`, `ds18b20`, `dht-temp-humidity` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor *(overheat alert)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [05 — Potentiometer analog input](05-potentiometer-analog-input.md)

## Concepts

### Comparing all 5 thermal sensors in your inventory

| `parts.yaml` id | Interface & Pin | Conversion / Protocol | Accuracy & Key Gotcha |
|-----------------|-----------------|-----------------------|-----------------------|
| `lm35` (TO-92) | Analog **`A0`** | Linear **10 mV / °C** (`250 mV = 25.0 °C`) → `tempC = (adc * 500.0) / 1024.0` | ±0.5 °C. **Flat face toward you: Left=5V, Mid=A0, Right=GND** — backwards = scorching hot! |
| `thermistor-10k` + `resistor-10k` | Analog **`A0`** | Non-linear NTC resistor (`10 kΩ @ 25 °C`, Beta ≈ 3950); resistance **drops** as temp rises | Needs Steinhart-Hart / Beta math + 10 kΩ divider. |
| `temp-sensor-module` (KY-013 / KY-028) | Analog **`A0`** (+ optional `DO`) | Pre-wired NTC thermistor + 10 kΩ resistor on PCB | Watch polarity: some KY-013 boards swap `S` and `−`! |
| `ds18b20` (1-Wire digital) | Digital **`D4`** | Dallas **1-Wire** bus (`OneWire` + `DallasTemperature` libs). Multiple sensors share ONE pin! | ±0.5 °C (-55 to +125 °C). Bare TO-92 needs **4.7 kΩ pull-up** `DQ → 5V` (breakout PCBs include it). |
| `dht-temp-humidity` (DHT11 / DHT22) | Digital **`D2`** | Single-wire timing protocol (`DHT sensor library` by Adafruit) | Reads **Temperature °C + Relative Humidity %RH**. Poll no faster than every **2 seconds**! |

## Wiring

![Temperature & Humidity Sensors Wiring Schematic](../images/wiring/22-temperature-and-humidity-sensors.jpg)

| Sensor | Uno `VCC` | Uno `GND` | Uno Signal Pin | Extra Component |
|--------|-----------|-----------|----------------|-----------------|
| `lm35` *(flat side facing you)* | Left pin → `5V` | Right pin → `GND` | Middle pin → **`A0`** | None |
| `thermistor-10k` / `temp-sensor-module` | `5V` | `GND` | Midpoint / `AO` → **`A0`** | `resistor-10k` if bare |
| `ds18b20` | `5V` | `GND` | `DQ` → **`D4`** | 4.7 kΩ `D4 → 5V` if bare |
| `dht-temp-humidity` | `5V` | `GND` | `DATA` / `S` → **`D2`** | Onboard pull-up on 3-pin PCB |
| Alert LED (`led-5mm`) | — | Cathode → `GND` | **`D8`** → `220 Ω` → Anode | Lights when `T > 28 °C` |

## Electrical schematic

![Electrical schematic — Lesson 22 — Temperature & Humidity Sensors (NTC, LM35, DS18B20, DHT)](../images/schematics/22-temperature-and-humidity-sensors.png)

## Minimal sketch (zero-library `lm35` on `A0` + `D8` overheat LED)

```cpp
// Lesson 22 - LM35 linear analog thermometer on A0 + overheat LED on D8
// (See notes below for 3-line DS18B20 or DHT11/DHT22 swap!)
constexpr uint8_t LM35_PIN = A0;
constexpr uint8_t LED_PIN  = 8;
constexpr float   ALERT_C  = 28.0f;

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  // Average 16 samples to cancel ADC jitter (~0.5 C per raw step)
  long sum = 0;
  for (uint8_t i = 0; i < 16; i++) { sum += analogRead(LM35_PIN); delay(5); }
  float avgAdc = sum / 16.0f;

  // 5.0 V / 1024 steps = 4.883 mV/step; LM35 = 10 mV/degC -> * 500.0 / 1024.0
  float tempC = (avgAdc * 500.0f) / 1024.0f;

  digitalWrite(LED_PIN, (tempC >= ALERT_C) ? HIGH : LOW);
  Serial.print("Temp = "); Serial.print(tempC, 1); Serial.println(" C");
  delay(500);
}
```

> **Swapping to `dht-temp-humidity` on `D2`:** install **DHT sensor library** (Adafruit), include `<DHT.h>`, create `DHT dht(2, DHT11);` *(change `DHT11` to `DHT22` if your housing is white instead of blue!)*, call `dht.begin()`, and read `dht.readTemperature()` & `dht.readHumidity()` every `2000 ms` (checking `isnan()`!).
>
> **Swapping to `ds18b20` on `D4`:** install **OneWire** + **DallasTemperature**, create `OneWire ow(4); DallasTemperature ds(&ow);`, call `ds.requestTemperatures(); float t = ds.getTempCByIndex(0);`. If it reads `-127.0 °C`, check wiring and the 4.7 kΩ pull-up!

## Common mistakes

- **Wiring `lm35` backwards:** it gets burning hot immediately — unplug USB at once and check the flat side!
- **Reading `dht-temp-humidity` faster than every 2 s:** returns `NaN` (not a number).
- **Getting `-127.00 °C` from `ds18b20`:** means the 1-Wire bus saw no device (missing pull-up resistor, swapped pins, or wrong `D4` pin number).

## Verify

1. Room temperature reads realistically (~20–26 °C) in Serial Monitor.
2. Pinch the sensor gently with warm fingers → temperature climbs past `28.0 °C` and the `D8` alert LED lights up!

## Next

1. [23 — Water level, soil moisture & PIR motion sensors](23-water-soil-and-pir-sensors.md) — power-gating anti-corrosion probes and infrared motion detection.

---

### See also

Optional: [projects/08-lcd-sensors](../../../projects/08-lcd-sensors/).

---

**Also available in:** [Polski](../pl/22-temperature-and-humidity-sensors.md)
