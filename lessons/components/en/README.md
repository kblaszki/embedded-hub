# Component mastery track (English)

Self-paced lessons to master every part you own ([inventory/parts.yaml](../../../inventory/parts.yaml)), then combine them into projects you care about (robots, weather stations, remote-controlled toys).

Polish mirror: [../pl/](../pl/). This track is **independent** of [kit-01-uno](../../kit-01-uno/).

## How to use

1. Work lessons in order within a stage (or jump if prerequisites are met).
2. Check **Success criteria** before marking yourself done.
3. Use Cursor skills (they update **en + pl** together):
   - `/propose-component-lessons`
   - `/author-component-lesson`
   - `/expand-component-lesson`

Template: [LESSON_TEMPLATE.md](LESSON_TEMPLATE.md).

## Stages

| # | Stage | Focus |
|---|-------|--------|
| 1 | **Fundamentals** | Breadboard, LED + resistor, GPIO, timing |
| 2 | **Inputs** | Buttons, pots, simple digital sensors |
| 3 | **Outputs** | PWM, buzzers, relays |
| 4 | **Displays** | 7-seg, LCD, OLED, keypad |
| 5 | **Sensors** | Temp/humidity, ultrasonic, soil, PIR, … |
| 6 | **Buses** | I2C, SPI, OneWire |
| 7 | **Motion** | Servo, stepper, L298N, 4WD |
| 8 | **Wireless** | ESP32 Wi-Fi / remote control |
| 9 | **Integration** | Multi-part capstones |

Status values: `Planned` | `Draft` | `Ready`.

## Progress

| # | Lesson | Stage | Parts covered | Status |
|---|--------|-------|---------------|--------|
| 01 | [Breadboard, LED, resistor](01-breadboard-led-resistor.md) | Fundamentals | `breadboard`, `led-5mm`, `resistor-220` | Ready |
| 02 | [Digital output blink](02-digital-output-blink.md) | Fundamentals | `arduino-uno-r3`, `led-5mm` | Ready |
| 03 | [Button + INPUT_PULLUP](03-button-input-pullup.md) | Inputs | `pushbutton-tactile`, `button-module`, `key-switch` | Ready |
| 04 | [Power boards & buck converters](04-power-boards-and-buck.md) | Fundamentals | `arduino-uno-r3`, `breadboard-power`, `buck-mp1584`, `battery-holder`, `battery-holder-4aa`, `battery-snap-9v` | Ready |
| 05 | [Potentiometer analog input](05-potentiometer-analog-input.md) | Inputs | `potentiometer` | Ready |
| 06 | [Transistors & DC motors](06-transistors-and-dc-motors.md) | Fundamentals | `transistor-s8050`, `transistor-s8550`, `resistor-1k`, `dc-motor-130`, `fan-dc-small` | Ready |
| 07 | [XY joystick & PS2 thumbstick](07-joystick-xy-and-ps2-pad.md) | Inputs | `joystick-xy`, `ps2-joystick` | Ready |
| 08 | [Rotary encoder](08-rotary-encoder.md) | Inputs | `rotary-encoder` | Ready |
| 09 | [4×4 matrix keypad](09-keypad-4x4.md) | Inputs | `keypad-4x4` | Ready |
| 10 | [Tilt, vibration, knock & impact switches](10-motion-shock-tilt-switches.md) | Inputs | `tilt-switch`, `magic-light-cup`, `vibration-switch`, `knock-sensor`, `impact-sensor` | Ready |
| 11 | [Magnetic reed & Hall effect sensors](11-magnetic-hall-and-reed-sensors.md) | Inputs | `reed-switch-mini`, `reed-switch-large`, `hall-switch`, `hall-magnetic`, `hall-linear`, `hall-analog` | Ready |
| 12 | [Metal touch & optical IR sensors](12-touch-and-optical-ir-sensors.md) | Inputs | `touch-metal`, `optical-break`, `obstacle-ir`, `line-tracker-module` | Ready |
| 13 | [RGB, dual-color & auto-blink LEDs](13-rgb-and-dual-color-leds.md) | Outputs | `rgb-led-cc`, `rgb-led-module`, `rgb-led-smd`, `led-dual-3mm-cc`, `led-dual-color`, `led-blink-auto` | Ready |
| 14 | [Active & passive buzzers](14-buzzers-active-and-passive.md) | Outputs | `buzzer-module`, `buzzer-active`, `buzzer-passive-small` | Ready |
| 15 | [1-channel relay module](15-relay-1ch-switching.md) | Outputs | `relay-1ch` | Ready |
| 16 | [74HC595 8-bit shift register](16-74hc595-shift-register.md) | Outputs | `74hc595` | Ready |
| 17 | [Laser diode & IR remote control](17-laser-and-ir-remote.md) | Outputs | `laser-module`, `ir-transmitter`, `ir-receiver`, `ir-remote` | Ready |
| 18 | [7-segment LED displays (1- & 4-digit)](18-seven-segment-displays.md) | Displays | `7seg-1digit`, `7seg-common-cathode`, `7seg-4digit` | Ready |
| 19 | [8×8 LED dot matrix (MAX7219)](19-led-matrix-8x8-max7219.md) | Displays | `led-matrix-8x8` | Ready |
| 20 | [I2C LCD 1602 & OLED 128×32](20-lcd1602-and-oled-i2c.md) | Displays | `lcd1602-i2c`, `lcd128x32-i2c` | Ready |
| 21 | [Light (LDR), flame & sound sensors](21-light-flame-and-sound-sensors.md) | Sensors | `photoresistor`, `resistor-10k`, `flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity` | Ready |
| 22 | [Temperature & humidity sensors](22-temperature-and-humidity-sensors.md) | Sensors | `thermistor-10k`, `lm35`, `temp-sensor-module`, `ds18b20`, `dht-temp-humidity` | Ready |
| 23 | [Water level, soil moisture & PIR motion](23-water-soil-and-pir-sensors.md) | Sensors | `water-sensor`, `soil-moisture`, `pir-motion` | Ready |
| 24 | [Ultrasonic HC-SR04 & optical pulse sensor](24-ultrasonic-hcsr04-and-pulse.md) | Sensors | `ultrasonic-hcsr04`, `pulse-sensor` | Ready |
| 25 | [Real-Time Clock (RTC) module](25-rtc-clock-module.md) | Buses | `rtc-module` | Ready |
| 26 | [6-axis IMU: MPU6050 (I2C)](26-gyro-mpu6050-i2c.md) | Buses | `gyro-module` | Ready |
| 27 | [RFID RC522 & SD card (SPI)](27-rfid-rc522-and-sd-card-spi.md) | Buses | `rfid-rc522`, `rfid-card`, `rfid-key-fob`, `sd-card-module` | Ready |
| 28 | [SG90 servo & 28BYJ-48 stepper (ULN2003)](28-servo-sg90-and-stepper-28byj48.md) | Motion | `servo-sg90`, `stepper-28byj-48`, `uln2003-stepper-driver` | Ready |
| 29 | [L298N driver, TT motors & Sensor Shield V5](29-l298n-tt-motors-and-shield.md) | Motion | `l298n-motor-driver`, `gear-motor-tt`, `tire-tt`, `encoder-disc-tt`, `sensor-shield-v5` | Ready |
| 30 | [ESP32 DevKit (Wi-Fi / BLE & 3.3 V)](30-esp32-devkit-wireless.md) | Wireless | `esp32-devkit` | Ready |

## Tools you have

Soldering iron and 3D printer are available for optional **Soldering** / **3D print** expansions in later lessons — not required for 01–03.
