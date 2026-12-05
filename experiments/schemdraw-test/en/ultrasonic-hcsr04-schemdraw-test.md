# HC-SR04

Test copy. The catalog loads [ultrasonic-hcsr04.md](../../../inventory/notes/en/ultrasonic-hcsr04.md). The wiring figure here comes from the circuit-diagram-generator skill. The pinout and the timing chart stay the hand-drawn SVGs.

## Basic information

- Name: ultrasonic distance sensor.
- Model: HC-SR04 (and compatible boards from the kits).
- Type: sensor.
- Use: distance to an obstacle on a robot, a proximity alarm, a simple level measurement.
- How it works: the module does not report centimetres. It sends a burst of sound and measures how long the echo takes to come back.
- Manufacturer: an HC-SR04-compatible module; the kits do not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V, not from a GPIO pin |
| Current draw | typically about 15 mA while measuring |
| Frequency | 40 kHz, 8 pulses per measurement |
| Range | about 2–400 cm (below 2 cm the reading is unreliable) |
| Beam angle | typically about 15° |
| Interface | digital, TRIG / ECHO |
| Minimum gap | 60 ms |

## Construction and pinout

![HC-SR04 pinout: VCC, TRIG, ECHO, GND](../../../inventory/notes/images/ultrasonic-hcsr04-pinout.svg)

Two round transducers sit on the front, and four pins run in a row along the bottom edge. The names are printed beside the pins. With the transducers facing you and the pins pointing down, left to right they are VCC, TRIG, ECHO, GND. The left transducer is often marked T and the right one R.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | the outer pin, labeled VCC | +5 V supply |
| TRIG | the second pin | input; a HIGH pulse of about 10 µs starts a measurement |
| ECHO | the third pin | 5 V output; stays HIGH for the round-trip flight time |
| GND | the outer pin opposite VCC | ground, shared with the board |

Swapping TRIG and ECHO gives zeros or nonsense readings.

## How it works, step by step

![TRIG pulse, 40 kHz burst, and ECHO time](../../../inventory/notes/images/ultrasonic-hcsr04-timing.svg)

1. The microcontroller sets TRIG LOW for a few microseconds, then HIGH for 10 µs, then LOW again.
2. The module sends 8 pulses at 40 kHz.
3. The wave reflects off an obstacle.
4. The module holds ECHO HIGH until the echo returns.
5. The length of that pulse is the round-trip flight time.
6. You calculate the distance from that time. Wait at least 60 ms between measurements.

The read is `pulseIn(ECHO, HIGH, 30000UL)`. A timeout of 30000 µs is required. Without it, `pulseIn` waits a full second when there is no echo.

## Formulas

Distance is half the path the sound travels there and back: `d = t * v / 2`.

- `d` is the distance to the obstacle.
- `t` is the length of the ECHO pulse.
- `v` is the speed of sound, about 343 m/s at 20°C, which is 0.0343 cm per microsecond.

So `cm = us * 0.0343 / 2`, which is `cm = us / 58.2`. Writing `us / 58` rounds that same formula. This note and the code use 58.2. When `pulseIn` returns 0, that means no echo, not a distance of zero.

## Wiring

![Wiring diagram for the HC-SR04 on an Arduino Uno: 5V to VCC, D10 to TRIG, D11 to ECHO, and a shared ground](../img/circuit-diagram.png)

Follow the colors: **red** wires carry power, **amber** wires carry signals, and **black** wires are ground. A dot means the wires are connected. Wires that only cross, with no dot, are not connected.

- **5V** goes to **VCC**.
- The Uno **GND** and the sensor **GND** both drop to the bottom rail.
- **D10**, an output, goes to **TRIG**.
- **D11**, an input, goes to **ECHO**.

### Breadboard

This is not a style switch. `schemdraw.pictorial` adds a breadboard and parts on a 0.1 inch grid. The library has no HC-SR04 and no Arduino Uno, so both are drawn here at that scale.

![HC-SR04 on a breadboard: pins in column E, rows 14–17, 5V and GND on the left rail, D10 to TRIG, D11 to ECHO](../img/pictorial-diagram.png)

The module's four pins go into column E, rows 14–17. Holes A–E in one row are already connected, so the pins must not sit side by side in a single row. The red jumper at row 14 hops over the ground rail. The amber wire from D10 lands on TRIG (row 15), and the one from D11 lands on ECHO (row 16).

On an Uno, ECHO goes straight to a digital pin, because the Uno runs at 5 V. On an ESP32, ECHO is too high for 3.3 V logic: 2 kΩ from ECHO to the pin and 1 kΩ from the pin to ground. That divider is not on the figure.

| Arduino Uno | HC-SR04 | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D10, output | TRIG | 10 µs pulse |
| D11, input | ECHO | 5 V pulse |

Wiring and schematic: [lesson 24](/en/components/24-ultrasonic-hcsr04-and-pulse/).

## Sample code

The interface is two GPIO pins, with no I2C, SPI, or UART. A library is not required. NewPing is an option, not a requirement.

```cpp
constexpr uint8_t TRIG_PIN = 10;
constexpr uint8_t ECHO_PIN = 11;

float readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (us == 0) return -1.0f;
  return us / 58.2f;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  Serial.println(readDistanceCm());
  delay(60);
}
```

## Limitations and problems

- A soft or porous surface (a curtain, foam) absorbs the sound and no echo comes back.
- A wall at an angle reflects the wave past the sensor.
- A second sonar in the same room mixes the echoes.
- The speed of sound rises with temperature, so the same time gives a slightly different distance.
- Range ends at about 4 m. The 30 ms timeout cuts off farther echoes anyway.

## Applications

- A robot that avoids obstacles.
- An alarm for “something is closer than 20 cm”.
- A simple level measurement in a tank.
- A door that opens when someone approaches.

## Sources

- Lesson in this repository: [lesson 24](/en/components/24-ultrasonic-hcsr04-and-pulse/).
