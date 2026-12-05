# ESP32 DevKit

## Basic information

- Name: a board with an ESP32 module.
- Model: a DevKit-class board from the Keyestudio kit, a WROOM module, 3.3 V logic.
- Type: controller board.
- Use: what the Uno does, plus Wi-Fi, at 3.3 V.
- How it works: the GPIO pins run at 3.3 V. The ADC measures up to 3.3 V. A 5 V pin on the board, when it exists, is the USB supply, not a logic level. A 5 V signal from a sensor needs a divider before it touches a GPIO.
- Manufacturer: a kit board. The chip is an ESP32.

## Technical specification

| Parameter | Value |
| --- | --- |
| Logic | 3.3 V. Above that, the pin is damaged |
| USB supply | 5 V on the USB rail, a regulator down to 3.3 V on the module |
| I2C in these notes | GPIO21 SDA, GPIO22 SCL |
| ADC while Wi-Fi is on | GPIO34 is input only and stays usable |
| Pin current | small, on the order of 10–20 mA. An LED through 220 Ω yes. A motor no |
| Divider from 5 V | 1 kΩ from the signal to the GPIO and 2 kΩ from the GPIO to ground gives about 3.3 V |

## Construction and pinout

![ESP32: 3V3, GND, GPIO](../images/esp32-devkit-pinout.svg)

Two rows of pins. The GPIO labels are not the Uno's D numbers in order. GPIO34, GPIO35, GPIO36, and GPIO39 are inputs only. They have no internal pull-up and they will not be outputs.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 3V3 | labeled 3V3 | 3.3 V output for sensors |
| 5V / VIN | by the USB connector | board supply, not logic |
| GND | several pins | ground |
| GPIO21 | left or right header, follow the silkscreen | SDA |
| GPIO22 | beside it | SCL |
| GPIO23 | an output | an example LED |
| GPIO34 | input only | ADC |

## How it works, step by step

1. You upload over USB, with the ESP32 board selected in the IDE.
2. An output holds at most 3.3 V.
3. An input from a 5 V sensor goes through a divider.

## Formulas

A divider from a 5 V signal: 1 kΩ from the sensor to the GPIO, 2 kΩ from the GPIO to ground.

`Vgpio = 5.0 * 2000 / (1000 + 2000) ≈ 3.3 V`

Without the divider the pin gets 5 V.

## Wiring

![GPIO23 to an LED](../images/esp32-devkit-wiring.svg)

The test LED: GPIO23, 220 Ω, anode, cathode to GND. A 3.3 V sensor, the OLED, and the MPU6050 take their supply from 3V3.

| Arduino Uno | ESP32 DevKit | Notes |
| --- | --- | --- |
| GPIO23 | anoda LED | through 220 Ω |
| GND | katoda | ground |
| 3V3 | VCC czujnika 3,3 V | do not feed 5 V in here |

Wiring and schematic: [lesson 30](/en/components/30-esp32-devkit-wireless/).

## Sample code

The same `digitalWrite`, different pin numbers. `LED_BUILTIN` on a clone is sometimes another GPIO. Here 23 is explicit.

```cpp
constexpr uint8_t PIN_LED = 23;

void setup() { pinMode(PIN_LED, OUTPUT); }

void loop() {
  digitalWrite(PIN_LED, HIGH);
  delay(200);
  digitalWrite(PIN_LED, LOW);
  delay(200);
}
```

The LED on GPIO23 blinks. An LED on the board, if there is one, may be on another number and does not have to blink with it. A 5 V sensor wired straight in, which goes quiet after a moment, reached a pin with no divider.

## Limitations and problems

- Input-only GPIOs will not drive HIGH, even though the sketch compiles.
- The Uno's `D2` does not exist. You move the number, not the plug to the same place on the header.
- Wi-Fi raises the current. The Uno's 3V3 pin will not power this board.
- Some pins print a boot log or blink at startup. Do not hang a relay on them without checking.

## Applications

- A sensor and a web page in one sketch.
- I2C with the OLED and the MPU6050 at 3.3 V, with no divider.

## Sources

- Lesson in this repository: [lesson 30](/en/components/30-esp32-devkit-wireless/).
