# Hardware — 11-ir-stepper

## Board

| Item | Value |
|------|-------|
| MCU board | Arduino Uno |
| Voltage | 5 V logic (Uno) |
| Clock | 16 MHz |

## Components

| Component | Qty | Role (why it is here) |
|-----------|-----|------------------------|
| IR receiver module | 1 | Converts remote IR flashes into a digital pulse train on OUT |
| IR remote | 1 | User input; each button sends a known command code |
| 28BYJ-48 stepper | 1 | Gearbox stepper; needs four coil drives, not a single PWM pin |
| ULN2003 driver board | 1 | Amplifies Arduino GPIO current so coils can be driven safely |
| Breadboard + jumpers | — | Prototyping |

On real hardware, power the ULN2003 / motor from the kit’s recommended supply (often the driver’s own Vin). Do not expect the Uno 5 V pin alone to run a stalled motor for long.

## Why these pins

| Pins | Why |
|------|-----|
| D3 | Any free digital input for `IRremote`; keep it off SPI/I2C if you later add those parts |
| D4–D7 | Four consecutive GPIOs for `Stepper` coil order; must match ULN2003 IN1–IN4 order |

Wokwi connects the simulated stepper coils directly to D4–D7 (no separate ULN2003 part). On the kit, always wire **Arduino → ULN2003 inputs → motor**, never Uno pins straight into the motor.

## Libraries

| Library | Source | Role in this project |
|---------|--------|----------------------|
| `IRremote` | Library Manager | Decodes NEC-style (and other) IR frames into a command byte |
| `Stepper` | Built-in | Sequences the four coil pins for steps |

Install a current pin-compatible `IRremote` package (API uses `IrReceiver.begin` / `decode` as in the sketch).
