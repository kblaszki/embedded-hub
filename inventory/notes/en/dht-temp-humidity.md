# DHT11 / DHT22

## Basic information

- Name: digital temperature and humidity sensor.
- Model: a DHT11 or DHT22 on a kit board. A blue housing is usually a DHT11, a white one is usually a DHT22.
- Type: sensor.
- Use: temperature and relative humidity for a weather station, an overheat alarm, or a greenhouse.
- How it works: this is not an analog input. On one data wire it times its own pulses and returns two results: degrees Celsius and percent humidity.
- Manufacturer: a DHT-compatible module. The kits do not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V on the module. The bare sensor is often 3.3 V capable too |
| Current draw | about 1–2.5 mA while measuring |
| DHT11 range | typically 0–50 °C and 20–80 %RH |
| DHT22 range | typically −40–80 °C and 0–100 %RH |
| DHT11 accuracy | typically ±2 °C and ±5 %RH |
| DHT22 accuracy | typically ±0.5 °C and ±2–5 %RH |
| Interface | one data pin, DHT timing protocol |
| Sample period | no faster than once every 2 s |

## Construction and pinout

![DHT pinout: VCC, DATA, GND](../images/dht-temp-humidity-pinout.svg)

The board has three pins in a row. The names are printed, usually VCC, DATA (or S), and GND. The data-line pull-up is already on the module. A bare sensor needs 10 kΩ from DATA to VCC.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | the outer pin labeled VCC or + | +5 V supply |
| DATA | the middle pin, labeled S or DATA | bidirectional data line |
| GND | the outer pin opposite VCC | ground, shared with the board |

The wrong type in code (DHT11 instead of DHT22) returns numbers that look plausible and are shifted.

## How it works, step by step

1. The microcontroller pulls DATA low for at least 1 ms, then releases the line.
2. The sensor answers with its own pulse and sends 40 bits: humidity, temperature, and a checksum.
3. The library turns that into degrees and percent. A `digitalRead` loop will not, because the gaps are microseconds.
4. After a read the sensor has to rest. The next measurement is 2 s later at the earliest.

## Wiring

![Uno: D2 to DATA](../images/dht-temp-humidity-wiring.svg)

On an Uno the data line goes straight to a digital pin. On an ESP32 the same pin is 3.3 V logic and still works if the module runs from 3.3 V. If you leave the supply at 5 V, check that DATA does not swing to 5 V.

| Arduino Uno | DHT11 / DHT22 | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2, wejście | DATA | DHT protocol |

Wiring and schematic: [lesson 22](/en/components/22-temperature-and-humidity-sensors/).

## Sample code

The interface is one GPIO pin, with no I2C or SPI. You need the DHT sensor library by Adafruit and its Adafruit Unified Sensor dependency. Pass DHT11 or DHT22 in the constructor to match the housing.

```cpp
#include <DHT.h>

constexpr uint8_t DHT_PIN = 2;
DHT dht(DHT_PIN, DHT11);  // DHT22 when the housing is white

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  float t = dht.readTemperature();
  float h = dht.readHumidity();
  if (isnan(t) || isnan(h)) {
    Serial.println("nan");
  } else {
    Serial.print(t);
    Serial.print(" C  ");
    Serial.print(h);
    Serial.println(" %");
  }
  delay(2000);
}
```

`nan` means the pulses did not assemble: wrong pin, wrong type, too short a gap, or a missing pull-up. A number is already degrees and percent. You do not convert it.

## Limitations and problems

- Reading faster than every 2 s returns the old value or `nan`.
- A DHT11 is weak below 20 % and above 80 % humidity.
- Steam, rain on the board, and a close breath keep the humidity high for a long time.
- A DATA wire longer than about a metre picks up noise and the checksum fails.

## Applications

- A weather station on an LCD.
- An alarm when the temperature passes 28 °C.
- A simple room hygrometer.

## Sources

- Lesson in this repository: [lesson 22](/en/components/22-temperature-and-humidity-sensors/).
