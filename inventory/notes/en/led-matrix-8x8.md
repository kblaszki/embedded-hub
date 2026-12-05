# 8×8 matrix MAX7219

## Basic information

- Name: 8×8 LED matrix with a driver.
- Model: a module with a MAX7219.
- Type: display.
- Use: an icon, a counter, a short animation.
- How it works: the MAX7219 multiplexes the 64 LEDs itself. You send bytes over SPI. Wiring from the DOUT side leaves the matrix dark, because that header is the output to the next module.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 5 V |
| Current | at intensity 15 and a full matrix, hundreds of mA. On USB keep the intensity low |
| Interface | SPI: DIN, CLK, CS (LOAD) |
| Chain | DOUT of one module goes to DIN of the next |

## Construction and pinout

![MAX7219 IN side: VCC, GND, DIN, CS, CLK](../images/led-matrix-8x8-pinout.svg)

Two pin headers. The one on the side marked IN is the input: VCC, GND, DIN, CS, CLK. The OUT header repeats the signal onward. CS is sometimes labeled LOAD.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | the IN side | 5 V |
| GND | the IN side | ground |
| DIN | the IN side, not DOUT | data, MOSI |
| CS | labeled CS or LOAD | latch |
| CLK | the IN side | clock |

## How it works, step by step

1. Bytes enter DIN on the CLK edges.
2. An edge on CS latches the data onto the LEDs.
3. The chip switches rows so fast that the eye sees a steady picture.
4. Brightness is a register, not current from an Arduino pin.

## Wiring

![Uno: D11, D13, D10](../images/led-matrix-8x8-wiring.svg)

On an Uno: DIN to D11, CLK to D13, CS to D10. Those are the hardware SPI pins.

| Arduino Uno | 8×8 matrix MAX7219 | Notes |
| --- | --- | --- |
| 5V | VCC | matrix supply |
| GND | GND | common ground |
| D11 | DIN | MOSI, IN side |
| D13 | CLK | SCK |
| D10 | CS | LOAD |

Wiring and schematic: [lesson 19](/en/components/19-led-matrix-8x8-max7219/).

## Sample code

The LedControl library by Eberhard Fahle. Intensity 3 is safe on USB.

```cpp
#include <LedControl.h>

LedControl lc(11, 13, 10, 1);

void setup() {
  lc.shutdown(0, false);
  lc.setIntensity(0, 3);
  lc.clearDisplay(0);
  lc.setLed(0, 0, 0, true);
}

void loop() {}
```

One lit LED in the corner means the IN side and the pin order are right. A fully dark matrix means intensity 0 or shutdown left on. A mirrored icon is a rotated module, not a wrong pin.

## Limitations and problems

- Wiring to DOUT lights nothing.
- Intensity 15 and a full image overload USB.
- A second module in the chain gets data only when the constructor's `numDevices` is greater than 1.

## Applications

- A status icon.
- A level bar of eight LEDs.

## Sources

- Lesson in this repository: [lesson 19](/en/components/19-led-matrix-8x8-max7219/).
