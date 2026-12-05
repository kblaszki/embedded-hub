# Soil moisture sensor

## Basic information

- Name: soil moisture sensor.
- Model: two electrodes on a fork plus, often, a board with AO and DO. The kit does not settle whether the fork is the resistive kind.
- Type: sensor.
- Use: a dry-versus-wet soil threshold for watering.
- How it works: wet soil conducts between the electrodes better than dry soil. AO is that divider's voltage. This is not a laboratory moisture percent.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V during the measurement |
| Interface | analog AO, threshold DO when a potentiometer is fitted |
| Unit | a raw ADC value or a threshold, not percent by volume |

## Construction and pinout

![Soil moisture: VCC, AO, DO, GND](../images/soil-moisture-pinout.svg)

The fork goes into the soil. The electronics board stays above the pot. On the board: VCC, GND, AO, sometimes DO. A bare fork may have only two wires, and then AO is on the module.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | supply from a GPIO, briefly |
| AO | labeled AO | moisture as a voltage |
| DO | labeled DO, if present | threshold from the potentiometer |
| GND | labeled GND | ground |

## How it works, step by step

1. You power the electrodes for a few milliseconds.
2. The soil between them closes the divider more strongly the wetter it is.
3. You read AO and turn the supply off.

## Wiring

![Uno: D7 powers the fork, A0 reads AO](../images/soil-moisture-wiring.svg)

The same as the water sensor: VCC from D7, AO to A0, common ground.

| Arduino Uno | Soil moisture sensor | Notes |
| --- | --- | --- |
| D7, wyjście | VCC | HIGH for 10 ms |
| GND | GND | common ground |
| A0 | AO | reading |

Wiring and schematic: [lesson 23](/en/components/23-water-soil-and-pir-sensors/).

## Sample code

An analog interface, with no library. Set the threshold 500 after the first dry and wet measurement.

```cpp
constexpr uint8_t PIN_PWR = 7;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_PWR, OUTPUT);
}

void loop() {
  digitalWrite(PIN_PWR, HIGH);
  delay(10);
  int raw = analogRead(A0);
  digitalWrite(PIN_PWR, LOW);
  Serial.println(raw < 500 ? "wet" : "dry");
  delay(2000);
}
```

The direction differs between boards: on one, wet is a small ADC value, on another it is large. Print the number in dry soil and in watered soil, and set the comparison for your piece. `wet` does not mean a specific percent.

## Limitations and problems

- A constant voltage on the electrodes dissolves the metal and the reading changes from week to week.
- Fertilizer and salt in the soil raise the conduction.
- A fork pushed in shallow measures the surface, not the roots.

## Applications

- A reminder to water.
- A threshold for a pump, with the pump driven separately, not from this pin.

## Sources

- Lesson in this repository: [lesson 23](/en/components/23-water-soil-and-pir-sensors/).
