# Water / rain sensor

## Basic information

- Name: a water sensor on exposed traces.
- Model: a board with a comb of traces plus, often, a small comparator module. The kit sometimes includes only the probe.
- Type: sensor.
- Use: detecting rain, or a level that has reached the traces.
- How it works: a dry board hardly conducts. Water between the traces lowers the resistance and the divider voltage changes. This is not a measurement in litres.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V, and only during the measurement |
| Interface | analog S or AO. DO when a comparator is fitted |
| Output | a raw ADC value. You choose the threshold |
| Trace life | electrolysis eats the copper when power stays on |

## Construction and pinout

![Water sensor: VCC, S, GND](../images/water-sensor-pinout.svg)

The probe has two or three terminals: plus, signal, minus. A comparator module, when it is attached, has VCC, GND, AO, DO. The electronics stay above the water. Only the traces go in.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | probe plus, or module VCC | supply switched from a GPIO for the measurement |
| S | probe signal, or AO | voltage that depends on the water |
| GND | minus | ground |

## How it works, step by step

1. For the measurement you apply 5 V to the probe plus.
2. Water between the traces changes the resistance.
3. You read A0 and immediately turn the probe supply off.
4. You set the dry-versus-wet threshold once, by looking at the numbers.

## Wiring

![Uno: D7 powers the probe, A0 reads S](../images/water-sensor-wiring.svg)

Take the probe plus from D7, not from a permanent 5 V. The probe lasts longer that way. S goes to A0.

| Arduino Uno | Water / rain sensor | Notes |
| --- | --- | --- |
| D7, wyjście | VCC | HIGH only for the 10 ms measurement |
| GND | GND | common ground |
| A0 | S | reading |

Wiring and schematic: [lesson 23](/en/components/23-water-soil-and-pir-sensors/).

## Sample code

An analog interface. No library is required. Power from a pin limits corrosion.

```cpp
constexpr uint8_t PIN_PWR = 7;

int readWater() {
  digitalWrite(PIN_PWR, HIGH);
  delay(10);
  int raw = analogRead(A0);
  digitalWrite(PIN_PWR, LOW);
  return raw;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_PWR, OUTPUT);
}

void loop() {
  int raw = readWater();
  Serial.println(raw > 400 ? "wet" : "dry");
  delay(1000);
}
```

The threshold 400 is a starting point, not a physical constant. First print the raw numbers dry and after a dip, then place the threshold between them. `wet` means the traces conduct, not that there are 2 cm of water.

## Limitations and problems

- A permanent 5 V on the traces eats the copper within days.
- Distilled water hardly conducts and looks like a dry board.
- Mud and scale keep conducting after the board dries.
- Module electronics in the water end the measurement for good.

## Applications

- A rain alarm on a windowsill.
- A signal that water reached a mark in a tank.

## Sources

- Lesson in this repository: [lesson 23](/en/components/23-water-soil-and-pir-sensors/).
