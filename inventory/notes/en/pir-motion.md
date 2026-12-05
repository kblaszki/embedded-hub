# PIR HC-SR501

## Basic information

- Name: passive infrared motion sensor.
- Model: an HC-SR501-class module, with a Fresnel dome on top.
- Type: sensor.
- Use: detecting that someone walked by, an alarm, a light on motion.
- How it works: the sensor does not measure distance. It sees a change in heat radiation between two fields. A person who walks sets OUT HIGH. A person who stands still disappears.
- Manufacturer: an HC-SR501-compatible module. The kit does not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5–20 V typical. On an Uno, use 5 V |
| Current draw | typically under 1 mA except at the moment of triggering |
| Output | HIGH at about 3.3 V when it sees motion |
| HIGH time | the Tx potentiometer, from a fraction of a second to a few minutes |
| Sensitivity | the Sx potentiometer, a reach of a few metres |
| Warm-up | 30–60 s after power-up, while OUT can be random |

## Construction and pinout

![PIR: VCC, OUT, GND](../images/pir-motion-pinout.svg)

Under the dome, on the bottom edge, are three pins. Reading the silkscreen, they are usually VCC, OUT, GND. Two potentiometers sit on the back: one for time, one for sensitivity. A jumper H / L, when fitted, chooses retrigger or single shot.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | the outer pin labeled VCC | 5 V supply |
| OUT | the middle pin | 3.3 V HIGH on motion |
| GND | the outer pin labeled GND | ground |

OUT is 3.3 V, so it goes straight into an Uno. It is safe on an ESP32 too. Do not confuse it with the HC-SR04 ECHO pin, which is 5 V.

## How it works, step by step

1. After power-up the module settles for half a minute. Ignore OUT during that time.
2. The lens splits the field of view into sectors.
3. A warm object crossing between sectors raises OUT.
4. OUT stays HIGH for the time set on the potentiometer, even after the motion has stopped.

## Wiring

![Uno: D2 to OUT](../images/pir-motion-wiring.svg)

VCC from 5 V, OUT to D2 as a plain input, with no pull-up, because the module holds the level itself.

| Arduino Uno | PIR HC-SR501 | Notes |
| --- | --- | --- |
| 5V | VCC | steady supply, not from a GPIO pin |
| GND | GND | common ground |
| D2, INPUT | OUT | HIGH = motion |

Wiring and schematic: [lesson 23](/en/components/23-water-soil-and-pir-sensors/).

## Sample code

The interface is one digital pin. No library is required.

```cpp
constexpr uint8_t PIN_PIR = 2;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_PIR, INPUT);
  delay(40000);
}

void loop() {
  Serial.println(digitalRead(PIN_PIR) == HIGH ? "motion" : "still");
  delay(100);
}
```

`motion` means HIGH. Just after start, before the `delay` in `setup` finishes, that word means nothing. A person standing still returns to `still` when the Tx time ends.

## Limitations and problems

- Glass, a thick curtain, and an object at the background temperature are hard to see.
- A draft, sun on the lens, and a heater cause false alarms.
- It does not measure distance or how many people there are.
- A time potentiometer set to minutes looks like a stuck HIGH.

## Applications

- A light switched by someone walking past.
- A presence alarm.

## Sources

- Lesson in this repository: [lesson 23](/en/components/23-water-soil-and-pir-sensors/).
