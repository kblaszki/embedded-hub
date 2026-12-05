# IR transmitter

## Basic information

- Name: infrared transmitter LED.
- Model: a diode around 940 nm, bare or on a small board.
- Type: actuator.
- Use: your own remote, a barrier with `ir-receiver` on the other side.
- How it works: the LED shines in infrared. A 38 kHz receiver hears it only when you blink it at that rate. A steady HIGH is darkness to the receiver. To a phone camera, a steady HIGH is a purple dot.
- Manufacturer: a kit part, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Wavelength | about 940 nm |
| Current | through a resistor, usually 220 Ω from 5 V. With no resistor the LED dies |
| Carrier | 38 kHz, to be heard by `ir-receiver` |
| Polarity | the longer leg is the anode. A module is labeled S and − |

## Construction and pinout

![IR LED: anode and cathode](../images/ir-transmitter-pinout.svg)

A bare LED: the longer leg to the resistor and the GPIO, the shorter leg to ground. A module: S, ground, sometimes VCC.

| Pin | Where to find it | Function |
| --- | --- | --- |
| A | the longer leg, or S | anode, through a resistor |
| K | the shorter leg, or − | cathode to ground |

## How it works, step by step

1. The GPIO blinks the LED about 38 thousand times a second for the length of a bit.
2. A gap with no light is a zero or a space, depending on the protocol.
3. The receiver on the other side sees the envelope.

## Wiring

![Uno: D3 through 220 Ω to the IR LED](../images/ir-transmitter-wiring.svg)

On D3, because IRremote 3 likes that pin for sending on an Uno. A 220 Ω resistor in series.

| Arduino Uno | IR transmitter | Notes |
| --- | --- | --- |
| D3 | anoda | through 220 Ω |
| GND | katoda | the shorter leg |

Wiring and schematic: [lesson 17](/en/components/17-laser-and-ir-remote/).

## Sample code

The IRremote library, the sender object. A plain `digitalWrite` lights the LED, but a 38 kHz receiver will not accept it.

```cpp
#include <IRremote.hpp>

void setup() {
  IrSender.begin(3);
}

void loop() {
  IrSender.sendNEC(0x00, 0x45, 0);
  delay(500);
}
```

The camera shows a flash, and a second Uno with `ir-receiver` prints `45` hex, when the NEC protocol and the address match your receiver. A flash with no reading means there is no carrier, or you are aiming past the receiver.

## Limitations and problems

- With no resistor the LED does not live long.
- A steady glow is not a command.
- Glass and sunlight weaken the link the same way they do with the remote.

## Applications

- Your own command to a second kit.
- A barrier, when the receiver faces the LED.

## Sources

- Lesson in this repository: [lesson 17](/en/components/17-laser-and-ir-remote/).
