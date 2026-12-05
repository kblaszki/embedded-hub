# Finger pulse sensor

## Basic information

- Name: optical pulse sensor.
- Model: a module with a green LED and a photodetector, the finger-clip kit class.
- Type: sensor.
- Use: a pulse waveform from a finger, a simple beat counter.
- How it works: green light reflects off the blood in a finger. The photodetector sees that reflection pulse. The output is an analog wave, not a finished BPM value.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V on the kit module. Some boards are 3.3 V only. Read the silkscreen |
| Interface | analog S |
| Signal | a wave around mid-scale, about once per heartbeat |
| Sample rate | 50–100 Hz is enough |

## Construction and pinout

![Pulse sensor: plus, minus, S](../images/pulse-sensor-pinout.svg)

Three wires or three pins: plus, minus, and S. You put the LED side against the fingertip. Moving the finger is louder than the pulse itself.

| Pin | Where to find it | Function |
| --- | --- | --- |
| + | red, or labeled + | supply |
| − | black, or GND | ground |
| S | purple, or labeled S | waveform to A0 |

## How it works, step by step

1. The LED shines into the finger.
2. The amount of reflected light changes as blood flows.
3. An amplifier on the board puts the wave on S.
4. You look for peaks. The gap between peaks is the time between beats.

## Formulas

When you know the gap `dt` in milliseconds between two peaks:

`bpm = 60000 / dt`

`analogRead` alone does not compute that. You first have to find a real peak, above a threshold and with a dead time of about 300 ms, so one beat is not counted twice.

## Wiring

![Uno: A0 to S](../images/pulse-sensor-wiring.svg)

S to A0. Hold the finger still. A lamp shining straight into the sensor lifts the whole wave.

| Arduino Uno | Finger pulse sensor | Notes |
| --- | --- | --- |
| 5V | + | supply, when the board is a 5 V board |
| GND | − | common ground |
| A0 | S | waveform |

Wiring and schematic: [lesson 24](/en/components/24-ultrasonic-hcsr04-and-pulse/).

## Sample code

This sketch only draws the wave on Serial. No library is required to see the pulse. You add BPM once the peaks are stable.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println(analogRead(A0));
  delay(10);
}
```

In the serial plotter you see a wave about once a second when the finger lies still. A flat line means no contact or the wrong pin. A line at 0 or at 1023 is saturation: shade the sensor or ease the pressure.

## Limitations and problems

- Hand motion is larger than the pulse and wrecks the peaks.
- A cold finger and nail polish weaken the signal.
- This is not a medical measurement.

## Applications

- A pulse waveform on a plot.
- Blinking an LED on the peaks.

## Sources

- Lesson in this repository: [lesson 24](/en/components/24-ultrasonic-hcsr04-and-pulse/).
