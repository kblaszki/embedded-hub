# Metal touch sensor

## Basic information

- Name: capacitive touch sensor.
- Model: a small board with a metal pad or an eyelet for a wire.
- Type: sensor.
- Use: a button with no mechanical contact, a touch on a case.
- How it works: a finger increases the pad's capacitance. The chip on the board switches DO. You do not have to close a circuit to ground.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V on a typical kit board. Some TTP223 chips accept 2.5–5.5 V |
| Interface | digital DO |
| Current | under 1 mA at rest, typically |

## Construction and pinout

![Touch: VCC, DO, GND](../images/touch-metal-pinout.svg)

Three pins: VCC, GND, and DO or S. The touch pad is on the other side of the board, or an eyelet. A long wire on the eyelet acts as a larger antenna and can be too sensitive.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | supply |
| DO | labeled S or DO | touch state |
| GND | labeled GND | ground |

## How it works, step by step

1. At rest the pad capacitance is small and DO holds its idle state.
2. A finger on the pad increases the capacitance.
3. The chip switches DO for as long as you touch, or latches it, when the board is in toggle mode. The mode is sometimes chosen by a jumper or a solder bridge.

## Wiring

![Uno: D2 to DO](../images/touch-metal-wiring.svg)

DO to D2. You touch the pad, not the signal pin.

| Arduino Uno | Metal touch sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| D2 | DO | state |

Wiring and schematic: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).

## Sample code

A plain digital read. No library is required.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  Serial.println(digitalRead(2) == HIGH ? "touch" : "idle");
  delay(50);
}
```

On some boards a touch is HIGH, on others it is LOW. If the word does not match your finger, invert the test. When the state stays after you lift the finger, the board is in latch mode.

## Limitations and problems

- A thick glove and very dry skin weaken the response.
- A long wire to the pad picks up an approach from a few centimetres.
- A missing common ground with a supply you hold in the other hand can be unstable. The circuit ground still has to be common with the board.

## Applications

- A button under a case.
- A lamp switch with one touch.

## Sources

- Lesson in this repository: [lesson 12](/en/components/12-touch-and-optical-ir-sensors/).
