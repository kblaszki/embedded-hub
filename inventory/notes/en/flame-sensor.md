# Flame sensor

## Basic information

- Name: flame sensor.
- Model: a module with an infrared-sensitive diode and a comparator, KY-026 class.
- Type: sensor.
- Use: detecting a flame in the diode's line of sight, not measuring room temperature.
- How it works: a flame shines in infrared. The diode on the board turns that into a voltage, and the comparator into a DO threshold. Daylight and a lamp can be visible too.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Interface | analog AO and digital DO |
| Direction | the face of the diode. From the side it hardly sees |
| Reach | tens of centimetres for a small flame, depending on the threshold |

## Construction and pinout

![Flame sensor: VCC, GND, AO, DO](../images/flame-sensor-pinout.svg)

Four pins: VCC, GND, AO, DO. The receiving diode is dark and faces forward. The potentiometer moves the DO threshold.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | 5 V supply |
| GND | labeled GND | ground |
| AO | labeled AO | raw infrared brightness |
| DO | labeled DO | flame threshold |

## How it works, step by step

1. The diode collects infrared from the direction it faces.
2. AO reports how strong that signal is.
3. DO switches when the signal passes the potentiometer threshold.

## Wiring

![Uno: A0 to AO, D2 to DO](../images/flame-sensor-wiring.svg)

AO to A0, DO to D2. Do not put the diode into the flame. It watches from a distance.

| Arduino Uno | Flame sensor | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | common ground |
| A0 | AO | signal strength |
| D2 | DO | threshold |

Wiring and schematic: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).

## Sample code

You read DO as an ordinary pin. AO tells you whether the threshold still has margin.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  Serial.print(analogRead(A0));
  Serial.print(" ");
  Serial.println(digitalRead(2) == LOW ? "flame" : "clear");
  delay(100);
}
```

On many boards DO is LOW when a flame is in view. Check with a lighter from a safe distance and invert the test if your board holds HIGH. AO alone, without DO, is already enough for a threshold in code.

## Limitations and problems

- Sun, a halogen lamp, and a fire in the background cause false alarms.
- Glass blocks infrared and the sensor goes quiet.
- This is not a smoke sensor or a thermometer.
- Do not bring the board up to the fire. The diode is supposed to watch, not burn.

## Applications

- A flame alarm in a model.
- Detecting whether a burner is lit.

## Sources

- Lesson in this repository: [lesson 21](/en/components/21-light-flame-and-sound-sensors/).
