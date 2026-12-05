# RTC DS1302 / DS3231

## Basic information

- Name: real-time clock.
- Model: the Uno kit is most often a DS1302, three wires. A board marked DS3231 is a different chip, I2C, address 0x68. You read the chip marking before you pick a library.
- Type: clock.
- Use: a time that survives reset and a USB disconnect, as long as the coin cell is good.
- How it works: the chip counts seconds itself. The microcontroller only reads registers. Without a battery, every reset returns to zero or to the date you wrote in `setup` with no guard.
- Manufacturer: a kit module. The brand depends on the chip on the board.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V on a typical kit board. The DS3231 itself is 3.3 V, but a ZS-042 module has a regulator |
| DS1302 | CLK, DAT, RST. Not I2C |
| DS3231 | I2C 0x68, SDA and SCL |
| Battery | CR2032. Without it the time dies with the supply |
| Accuracy | a DS1302 drifts minutes per month. A DS3231 typically drifts much less, because it compensates temperature |

## Construction and pinout

![DS1302: VCC, GND, CLK, DAT, RST](../images/rtc-module-pinout.svg)

DS1302: pins VCC, GND, CLK, DAT, RST. DS3231: VCC, GND, SDA, SCL, sometimes SQW. The battery slides in plus upward, matching the drawing in the holder.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V |
| GND | labeled GND | ground |
| CLK | DS1302 only | clock, D6 |
| DAT | DS1302 only | data, D7 |
| RST | DS1302 only, labeled RST or CE | chip enable, D5 |
| SDA | DS3231 only | A4 |
| SCL | DS3231 only | A5 |

## How it works, step by step

1. After power-up you read the time from the chip.
2. If the year is 2000 or the time is zero, and the battery is new, you set the date once and then you do not repeat that on every `setup`.
3. Later starts only read.

## Wiring

![Uno: D6 CLK, D7 DAT, D5 RST](../images/rtc-module-wiring.svg)

Below is the DS1302, because that is the chip in most of the Uno kit. A DS3231 is wired like any I2C device: SDA to A4, SCL to A5.

| Arduino Uno | RTC DS1302 / DS3231 | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | ground |
| D6 | CLK | DS1302 |
| D7 | DAT | DS1302 |
| D5 | RST | DS1302 |

Wiring and schematic: [lesson 25](/en/components/25-rtc-clock-module/).

## Sample code

For the DS1302, the Rtc by Makuna library. Swapping DAT and CLK produces a date like 2165-165-165 or all zeros. For a DS3231 you use RTClib and `RTC_DS3231`, not this sketch.

```cpp
#include <ThreeWire.h>
#include <RtcDS1302.h>

ThreeWire link(7, 6, 5);
RtcDS1302<ThreeWire> rtc(link);

void setup() {
  Serial.begin(9600);
  rtc.Begin();
  if (!rtc.IsDateTimeValid()) {
    rtc.SetDateTime(RtcDateTime(__DATE__, __TIME__));
  }
}

void loop() {
  RtcDateTime now = rtc.GetDateTime();
  Serial.println(now.Hour());
  delay(1000);
}
```

An hour that advances every second and survives a USB reset means the battery and the pins are right. An hour that returns to the compile time after reset means `SetDateTime` sits in `setup` with no guard, or the battery is empty.

## Limitations and problems

- The DS1302 and the DS3231 do not share pins or a library.
- A DS3231 at 0x68 collides with an MPU6050 at the same address.
- A battery inserted backwards does not hold the time, and sometimes does not fit the holder.

## Applications

- A timestamp in a log on an SD card.
- An alarm at a fixed time.

## Sources

- Lesson in this repository: [lesson 25](/en/components/25-rtc-clock-module/).
