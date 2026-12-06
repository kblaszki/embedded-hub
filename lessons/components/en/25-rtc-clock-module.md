# Lesson 25 — Real-Time Clock (RTC) Module (DS1302 / DS3231)

| Field | Value |
|-------|-------|
| **Stage** | Buses |
| **Status** | Ready |
| **Parts focus** | `rtc-module` |

## Component visual preview

| <img src="../../../inventory/images/rtc-module.jpg" width="110" alt="rtc-module" /> |
|:---:|
| `rtc-module` |

## Goal

Identify which RTC chip is on your `rtc-module` (**DS1302** 3-wire vs **DS3231** I2C — they use completely different pins and libraries!), keep accurate calendar date & time across power cuts using the CR2032 coin battery, avoid the classic "reset clock on every reboot" mistake, and trigger a scheduled alarm LED (`D8`) on Arduino Uno.

## Success criteria

- [ ] You inspect the black IC silkscreen on your `rtc-module` to confirm **DS1302** (`CLK`, `DAT`, `RST`) vs **DS3231** (`SDA`, `SCL`, I2C `0x68`).
- [ ] You understand the **two-upload rule**: upload once with `setDateTime` enabled to write the compile timestamp, then **comment out** the set-time line and re-upload so power cycles keep real time!
- [ ] Serial Monitor prints live `YYYY-MM-DD HH:MM:SS` that survives unplugging USB and plugging it back in 10 seconds later.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rtc-module.jpg" width="48" alt="rtc-module" /> | 1 | Real-Time Clock module (with CR2032 coin battery) | `rtc-module` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor *(scheduled alarm indicator)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [20 — LCD 1602 & OLED 128×32 on I2C](20-lcd1602-and-oled-i2c.md)

## Concepts

### Check your `rtc-module` chip first! (DS1302 vs DS3231)

| Feature | **DS1302** *(most common in Kit 01)* | **DS3231** *(ZS-042 I2C board)* |
|---------|--------------------------------------|---------------------------------|
| Silkscreen pins | `VCC`, `GND`, **`CLK`**, **`DAT`**, **`RST`** (5 pins) | `VCC`, `GND`, **`SDA`**, **`SCL`** (+ `SQW`, `32K`) |
| Protocol | 3-wire synchronous serial (any 3 digital pins) | **I2C** (`A4` SDA, `A5` SCL, fixed address **`0x68`**) |
| Accuracy | ~±2–5 s/day (external 32.768 kHz silver cylinder) | ±2 ppm (~1 min/year, temperature-compensated!) |
| Arduino Library | **`Rtc by Makuna`** (`ThreeWire.h` + `RtcDS1302.h`) | **`RTClib`** by Adafruit (`Wire.h` + `RTClib.h`) |

- **Why not just use `millis()`?** Arduino Uno resets `millis()` to `0` on every reboot and drifts by minutes per day. An RTC runs on a dedicated 32.768 kHz quartz crystal powered by its CR2032 coin cell for **years** while Arduino is unplugged!

## Wiring

![Real-Time Clock Module (DS1302 3-Wire & DS3231 I2C Alternative) Schematic](../images/wiring/25-rtc-clock-module.svg)

| Arduino Uno | **DS1302** (`rtc-module`) | **DS3231** *(if I2C variant)* |
|-------------|---------------------------|-------------------------------|
| `5V` | `VCC` | `VCC` |
| `GND` | `GND` | `GND` |
| `D6` | `CLK` / `SCLK` | *(unused)* |
| `D7` | `DAT` / `I/O` | *(unused)* |
| `D5` | `RST` / `CE` | *(unused)* |
| `A4` / `A5` | *(unused)* | `SDA` / `SCL` (I2C `0x68`) |
| `D8` | `220 Ω` → Alarm LED → `GND` | `220 Ω` → Alarm LED → `GND` |

## Electrical schematic

![Electrical schematic — Lesson 25 — Real-Time Clock (RTC) Module (DS1302 / DS3231)](../images/schematics/25-rtc-clock-module.png)

## Minimal sketch (DS1302 with `Rtc by Makuna` + 10-second chime LED)

```cpp
// Lesson 25 - DS1302 RTC (CLK=D6, DAT=D7, RST=D5) + Alarm LED on D8
// Install via Arduino Library Manager: "Rtc by Makuna"
#include <ThreeWire.h>
#include <RtcDS1302.h>

constexpr uint8_t RTC_DAT = 7;
constexpr uint8_t RTC_CLK = 6;
constexpr uint8_t RTC_RST = 5;
constexpr uint8_t LED_PIN = 8;

ThreeWire myWire(RTC_DAT, RTC_CLK, RTC_RST);
RtcDS1302<ThreeWire> rtc(myWire);

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
  rtc.Begin();

  RtcDateTime compiled(__DATE__, __TIME__);
  if (rtc.GetIsWriteProtected()) rtc.SetIsWriteProtected(false);
  if (!rtc.GetIsRunning())       rtc.SetIsRunning(true);

  // Only updates RTC if battery was lost or RTC clock lags behind compile time!
  if (!rtc.IsDateTimeValid() || rtc.GetDateTime() < compiled) {
    Serial.println("Setting RTC to PC compile time...");
    rtc.SetDateTime(compiled);
  }
}

void loop() {
  RtcDateTime now = rtc.GetDateTime();
  char buf[24];
  snprintf(buf, sizeof(buf), "%04u-%02u-%02u %02u:%02u:%02u",
           now.Year(), now.Month(), now.Day(),
           now.Hour(), now.Minute(), now.Second());
  Serial.println(buf);

  // Example schedule: blink LED for 5 seconds at the start of every minute
  digitalWrite(LED_PIN, (now.Second() < 5) ? HIGH : LOW);
  delay(1000);
}
```

> **Using a DS3231 I2C `rtc-module` instead?** Wire `A4 → SDA`, `A5 → SCL`, install **RTClib** by Adafruit, call `rtc.begin()`, and set time once via `if (rtc.lostPower()) rtc.adjust(DateTime(F(__DATE__), F(__TIME__)));`.

## Common mistakes

- **Unconditionally calling `rtc.SetDateTime(compiled)` on every `setup()`:** every time you unplug and replug Arduino, it rewinds the clock back to the exact minute you compiled the sketch! Always guard it with `if (!rtc.IsDateTimeValid() || rtc.GetDateTime() < compiled)` (or comment it out on your second upload).
- **Coin battery upside-down or missing:** CR2032 `+` flat side faces **UP**; without it, time resets to `2000-01-01` after power loss.
- **Swapped `DAT` and `CLK` on DS1302:** reads `2000-00-00 00:00:00` or `2165-165-165`!

## Verify

1. Upload sketch → Serial Monitor prints today's date & time ticking every second, and `D8` LED lights during seconds `00..04` of each minute.
2. Unplug Uno USB for 15 seconds, plug back in, open Serial Monitor → the clock advanced by 15 seconds on battery power!

## Next

1. [26 — 6-Axis IMU: MPU6050 gyroscope & accelerometer (I2C)](26-gyro-mpu6050-i2c.md) — tilt angles and angular velocity.

---

**Also available in:** [Polski](../pl/25-rtc-clock-module.md)
