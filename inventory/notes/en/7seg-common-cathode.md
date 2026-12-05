# 7-segment, common cathode

## Basic information

- Name: 7-segment display with a common cathode.
- Model: the same kind of package as `7seg-1digit`, once you have confirmed that COM goes to ground and a segment lights on HIGH.
- Type: display.
- Use: one digit. This entry exists so the common electrode is not confused with a separate piece in the box.
- How it works: all segment cathodes are tied together. Current enters at the segment anode, through a resistor, and leaves by the common cathode to ground.
- Manufacturer: a kit part. The quantity in `parts.yaml` is not counted apart from `7seg-1digit`.

## Technical specification

| Parameter | Value |
| --- | --- |
| COM | to GND |
| Segment | HIGH lights it, through 220 Ω |
| Current | about 10–15 mA per bar |
| Electrode test | COM to 5 V and the segment LOW, if this package is actually common anode |

## Construction and pinout

![Common cathode: COM to ground](../images/7seg-common-cathode-pinout.svg)

The pin layout is the same as in the `7seg-1digit` note. Before you trust this entry's name, test it: COM to GND, one bar through 220 Ω to 5 V. If it lights, it is cathode. If it stays dark, and lights with COM at 5 V and the bar at ground, it is anode.

| Pin | Where to find it | Function |
| --- | --- | --- |
| 10 g | top, far left | segment g |
| 9 f | top | segment f |
| 8 COM | top, middle | cathode to GND |
| 7 a | top | segment a |
| 6 b | top, far right | segment b |
| 1 e | bottom, far left | segment e |
| 2 d | bottom | segment d |
| 3 COM | bottom, middle | cathode to GND |
| 4 c | bottom | segment c |
| 5 DP | bottom, far right | decimal point |

## How it works, step by step

1. You confirm the electrode with a one-bar test.
2. COM goes to GND.
3. Each segment gets its own 220 Ω and a GPIO pin.

## Wiring

![COM to GND, segments through 220 Ω](../images/7seg-common-cathode-wiring.svg)

The wiring is identical to `7seg-1digit`.

| Arduino Uno | 7-segment, common cathode | Notes |
| --- | --- | --- |
| D2 | a | 220 Ω |
| D3 | b | 220 Ω |
| D4 | c | 220 Ω |
| D5 | d | 220 Ω |
| D6 | e | 220 Ω |
| D7 | f | 220 Ω |
| D8 | g | 220 Ω |
| D9 | DP | 220 Ω |
| GND | COM pin 3 | common cathode |
| GND | COM pin 8 | second common pin |

Wiring and schematic: [lesson 18](/en/components/18-seven-segment-displays/).

## Sample code

Use the sketch from the `7seg-1digit` note. A HIGH bit means lit.

```cpp
void setup() {
  pinMode(2, OUTPUT);
  digitalWrite(2, HIGH);
}

void loop() {}
```

One bar from this sketch, with D2 on segment a through 220 Ω and COM on GND, confirms common cathode. Dark means the wrong electrode or the wrong segment pin.

## Limitations and problems

- This entry may be the same physical part as `7seg-1digit`. Do not assume you have two displays.
- Common anode with COM at ground will not light.

## Applications

- The same digit as `7seg-1digit`, after the cathode is confirmed.

## Sources

- Lesson in this repository: [lesson 18](/en/components/18-seven-segment-displays/).
