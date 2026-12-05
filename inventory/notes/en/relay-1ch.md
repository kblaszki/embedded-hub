# 1-channel relay

## Basic information

- Name: relay module.
- Model: one channel. On the kit boards it usually turns on with LOW.
- Type: actuator.
- Use: switching a circuit that should not run through a GPIO pin: a lamp at a safe voltage, another supply, a valve within the contact rating.
- How it works: the coil pulls the contact. COM is the common pole. NO is shorted to COM while the coil is on. NC is shorted while the coil rests. Opto-isolation on the board separates logic from the contacts only when the coil ground and the load ground are truly separate. On the bench you still join the control-side grounds.
- Manufacturer: a kit module, with no single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Coil | 5 V, about 70 mA. Two of these at once are already a reason to use an external 5 V |
| Input | IN, usually active-LOW |
| Contact | COM, NO, NC. The case print states the voltage and current. Do not exceed it |
| LED | lights when the coil is on |

## Construction and pinout

![Relay: VCC, GND, IN, and COM, NO, NC](../images/relay-1ch-pinout.svg)

On the low side: VCC, GND, IN. On the terminal side: COM, NO, NC. A screwdriver on a terminal is not a logic pin.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | the coil side | 5 V for the coil |
| GND | the coil side | logic ground |
| IN | the coil side | LOW usually turns it on |
| COM | terminal | common pole of the load |
| NO | terminal | shorted to COM when on |
| NC | terminal | shorted to COM at rest |

## How it works, step by step

1. LOW on IN lets the coil current flow.
2. The contact moves from NC to NO. You hear a click.
3. HIGH, or a released input, lets the contact fall back.

## Wiring

![Uno: D7 to IN, LED on NO](../images/relay-1ch-wiring.svg)

On the bench the load is an LED with a 220 Ω resistor, not the mains. COM gets 5 V, NO goes through the resistor to the anode, and the cathode goes to ground. IN is on D7.

| Arduino Uno | 1-channel relay | Notes |
| --- | --- | --- |
| 5V | VCC | coil |
| GND | GND | control ground |
| D7 | IN | active-LOW |
| 5V | COM | safe demo |
| NO | LED przez 220 Ω | lights after the click |

Wiring and schematic: [lesson 15](/en/components/15-relay-1ch-switching/).

## Sample code

Active-LOW. No library is required. Do not put mains into this sketch.

```cpp
void setup() {
  pinMode(7, OUTPUT);
  digitalWrite(7, HIGH);
}

void loop() {
  digitalWrite(7, LOW);
  delay(500);
  digitalWrite(7, HIGH);
  delay(500);
}
```

A click and the LED twice a second mean IN is active-LOW and NO is the right terminal. An LED that is on at rest means you used NC. No click means the coil has no 5 V or no ground.

## Limitations and problems

- The contact sparks on an inductive load. A coil on the NO side needs a flyback diode.
- Coil current from the 5 V pin, times several modules, resets USB.
- Mains voltage on a classroom module stays off this bench. Start from 5 V and an LED.

## Applications

- Switching a 5 V or 12 V lamp from a separate supply.
- Switching a load that should click, rather than whine the way a transistor does.

## Sources

- Lesson in this repository: [lesson 15](/en/components/15-relay-1ch-switching/).
