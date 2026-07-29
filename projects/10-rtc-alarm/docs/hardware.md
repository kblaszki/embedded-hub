# Hardware — 10-rtc-alarm

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| RTC module (DS1307 in Wokwi / often DS1302 in kit) | 1 | Keeps time with a crystal; backup battery survives USB unplug |
| CR2032 (or module battery) | 1 | Powers RTC when Uno is off |
| LED 5 mm | 1 | Alarm indicator |
| Resistor 220 Ω | 1 | Limits LED current |
| Breadboard + jumpers | — | Prototyping |

## Why these pins

| Pins | Why |
|------|-----|
| A4 (SDA), A5 (SCL) | Hardware I2C on Uno — required for DS1307 / `Wire` + `RTClib` |
| D13 | Convenient LED pin (onboard LED); any GPIO works with an external LED |

### Kit DS1302 (if you leave Wokwi’s I2C sketch)

DS1302 uses three GPIOs (typically labeled **CLK**, **DAT**, **RST** on the module), not A4/A5. You would swap to a DS1302 library and different pin defines — this sketch does **not** do that yet; it matches the Wokwi DS1307 diagram.

## Libraries

| Library | Source | Role in this project |
|---------|--------|----------------------|
| `Wire` | Built-in | I2C bus for DS1307 |
| `RTClib` | Library Manager | `RTC_DS1307`, `DateTime`, `adjust` / `now` |

For a physical DS1302 module, install a DS1302-oriented library and follow that module’s silkscreen — do not expect A4/A5 I2C wiring to work on DS1302.
