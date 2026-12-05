# Arduino Uno R3

## Basic information

- Name: a board with an ATmega328P microcontroller.
- Model: Arduino Uno R3 compatible. The kit is a clone.
- Type: controller board.
- Use: every sketch in these notes that talks about D and A pins.
- How it works: a program in flash sets pins as 5 V inputs or outputs. The ADC measures 0–5 V in 1024 steps. The 5 V pin is the regulator's output, not an input.
- Manufacturer: an Uno-compatible clone. The kit does not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Logic | 5 V |
| 5V pin | an output, up to about 400 mA from USB, less when the regulator is hot |
| 3.3V pin | a small-current output, about 50–150 mA. Enough for the RC522, not for a motor |
| VIN / DC | 7–12 V into the regulator. A 4×AA holder is too low |
| ADC | A0–A5, 10 bits, 5 V reference |
| PWM | pins with a tilde: 3, 5, 6, 9, 10, 11 |
| I2C | A4 SDA, A5 SCL |
| SPI | 11 MOSI, 12 MISO, 13 SCK |
| Interrupts | D2 and D3 |

## Construction and pinout

![Uno: 5 V, ground, D and A pins](../images/arduino-uno-r3-pinout.svg)

The USB connector and the DC jack are on one edge. Digital pins 0–13 are on the other long edge, analog and power opposite them. D0 and D1 are also the serial lines to USB. Do not hang a sensor on them while you use Serial.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 5V | the power header | 5 V output |
| 3.3V | next to 5V | 3.3 V output |
| GND | several pins | ground |
| VIN | next to ground | 7–12 V input |
| D0 D1 | by the USB connector | RX TX, leave free while using Serial |
| D2 D3 | digital | interrupts |
| A4 A5 | analog | I2C or ADC |

## How it works, step by step

1. USB powers the board and uploads the sketch.
2. `pinMode` sets the direction.
3. `digitalWrite` and `digitalRead` work at 5 V.
4. `analogRead` returns 0–1023 for 0–5 V.

## Wiring

![USB or VIN](../images/arduino-uno-r3-wiring.svg)

For the first trials, USB is enough. Motors and servos under load get a separate supply and a common ground.

| Zasilanie | Uno | Notes |
| --- | --- | --- |
| USB | gniazdo | bench power and the program |
| VIN | 7–12 V | when USB is not enough |

Wiring and schematic: [lesson 02](/en/components/02-digital-output-blink/), [lesson 04](/en/components/04-power-boards-and-buck/).

## Sample code

The LED on the board at D13 blinks with no parts. That is the shortest test that the clone is alive.

```cpp
void setup() { pinMode(LED_BUILTIN, OUTPUT); }

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);
  delay(200);
  digitalWrite(LED_BUILTIN, LOW);
  delay(200);
}
```

The LED by D13 blinks. It does not blink, and the port is visible: the wrong board type in the IDE. There is no port: a charge-only cable, or no permission on the serial port.

## Limitations and problems

- A GPIO pin does not power a motor.
- 5 V on a pin is too high for a bare ESP32 and for the RC522.
- A 4×AA holder on VIN resets the board, because the regulator needs headroom above 5 V.
- A sensor on D0 and D1 blocks uploads.

## Applications

- The board for every 5 V lesson.

## Sources

- Lesson in this repository: [lesson 02](/en/components/02-digital-output-blink/).
- Lesson in this repository: [lesson 04](/en/components/04-power-boards-and-buck/).
