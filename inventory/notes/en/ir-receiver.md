# 38 kHz IR receiver

## Basic information

- Name: infrared receiver for remotes.
- Model: VS1838B or TSOP class, a module or a bare package. The leg order on a module and on a bare package often differs.
- Type: sensor.
- Use: reading a button from a remote.
- How it works: it responds to infrared chopped at about 38 kHz. A plain lamp and the sun do not imitate that, so the output is digital and already demodulated. A remote held down does not put a 38 kHz wave on the pin. It puts bursts of bits.
- Manufacturer: a kit part. A bare package is often a VS1838B.

## Technical specification

| Parameter | Value |
| --- | --- |
| Voltage | 5 V |
| Carrier | 38 kHz |
| Output | active low, protocol pulses |
| Interface | one digital pin |

## Construction and pinout

![IR receiver: OUT, GND, VCC](../images/ir-receiver-pinout.svg)

Module: labels S or OUT, VCC, GND. A bare VS1838B, lens toward you, legs down: usually OUT, GND, VCC from the left. Another package has another order. Reversed polarity heats the dome in a second. Touch it after the first power-up.

| Pin | Where to find it | Function |
| --- | --- | --- |
| OUT | S on a module, the left leg of a typical VS1838B | pulses to D2 |
| GND | the middle of a typical package, or the GND label | ground |
| VCC | the right leg of a typical package, or the VCC label | 5 V |

Check the silkscreen or the package note before you trust the order in this note. Swapped 5 V and GND heat the receiver.

## How it works, step by step

1. The remote sends a burst of pulses on a 38 kHz carrier.
2. The receiver strips the carrier and leaves the envelope on OUT.
3. A library measures the pulse lengths and assembles a button code.

## Wiring

![Uno: D2 to OUT](../images/ir-receiver-wiring.svg)

OUT to D2, because the IRremote library likes an interrupt. VCC from 5 V.

| Arduino Uno | 38 kHz IR receiver | Notes |
| --- | --- | --- |
| 5V | VCC | supply |
| GND | GND | ground |
| D2 | OUT | signal |

Wiring and schematic: [lesson 17](/en/components/17-laser-and-ir-remote/).

## Sample code

The IRremote library. Library versions rename classes. This sketch is for IRremote 3.x: `IrReceiver`.

```cpp
#include <IRremote.hpp>

void setup() {
  Serial.begin(9600);
  IrReceiver.begin(2, DISABLE_LED_FEEDBACK);
}

void loop() {
  if (!IrReceiver.decode()) return;
  Serial.println(IrReceiver.decodedIRData.command, HEX);
  IrReceiver.resume();
}
```

The same remote key gives the same HEX byte. A different key gives a different byte. Zero or noise with no remote means a light that really does carry 38 kHz, or the wrong pin. A dome that is hot after start: remove power and swap VCC and GND.

## Limitations and problems

- A fluorescent lamp and sun straight into the lens shorten the range.
- A different remote protocol lays the bits out differently. You store the code you see, not a code from an example online.
- Two remotes at once produce garbage.

## Applications

- Turning an output on with a chosen key.
- Changing a robot mode.

## Sources

- Lesson in this repository: [lesson 17](/en/components/17-laser-and-ir-remote/).
