# Tor opanowania komponentów (Polski)

Lekcje we własnym tempie — każdy element z [inventory/parts.yaml](../../../inventory/parts.yaml), potem łączenie w projekty (roboty, stacje pogodowe, zdalnie sterowane zabawki).

Wersja angielska: [../en/](../en/). Tor **niezależny** od [kit-01-uno](../../kit-01-uno/).

## Jak korzystać

1. Idź po kolei w ramach etapu (albo skacz, jeśli znasz wymagania wstępne).
2. Odznacz **Kryteria sukcesu**, zanim uznasz lekcję za zrobioną.
3. Skille Cursora (aktualizują **en + pl** naraz):
   - `/propose-component-lessons`
   - `/author-component-lesson`
   - `/expand-component-lesson`

Szablon: [LESSON_TEMPLATE.md](LESSON_TEMPLATE.md).

## Etapy

| # | Stage (EN) | Etap (PL) | Fokus |
|---|------------|-----------|--------|
| 1 | Fundamentals | **Podstawy** | Płytka stykowa, LED + rezystor, GPIO, timing |
| 2 | Inputs | **Wejścia** | Przyciski, potencjometry, proste czujniki cyfrowe |
| 3 | Outputs | **Wyjścia** | PWM, buzzery, przekaźniki |
| 4 | Displays | **Wyświetlacze** | 7-seg, LCD, OLED, keypad |
| 5 | Sensors | **Czujniki** | Temp/wilgotność, ultrasoniczny, gleba, PIR, … |
| 6 | Buses | **Magistrale** | I2C, SPI, OneWire |
| 7 | Motion | **Ruch** | Serwo, stepper, L298N, 4WD |
| 8 | Wireless | **Bezprzewodowo** | ESP32 Wi-Fi / sterowanie zdalne |
| 9 | Integration | **Integracja** | Projekty łączące wiele części |

Status: `Planned` | `Draft` | `Ready`.

## Postęp

| # | Lekcja | Stage | Omawiane części | Status |
|---|--------|-------|-----------------|--------|
| 01 | [Płytka stykowa, LED, rezystor](01-breadboard-led-resistor.md) | Fundamentals | `breadboard`, `led-5mm`, `resistor-220` | Ready |
| 02 | [Miganie wyjścia cyfrowego](02-digital-output-blink.md) | Fundamentals | `arduino-uno-r3`, `led-5mm` | Ready |
| 03 | [Przycisk + INPUT_PULLUP](03-button-input-pullup.md) | Inputs | `pushbutton-tactile`, `button-module`, `key-switch` | Ready |
| 04 | [Płytki zasilające i przetwornice buck](04-power-boards-and-buck.md) | Fundamentals | `arduino-uno-r3`, `breadboard-power`, `buck-mp1584`, `battery-holder`, `battery-holder-4aa`, `battery-snap-9v` | Ready |
| 05 | [Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md) | Inputs | `potentiometer` | Ready |
| 06 | [Tranzystory i silniki DC](06-transistors-and-dc-motors.md) | Fundamentals | `transistor-s8050`, `transistor-s8550`, `resistor-1k`, `dc-motor-130`, `fan-dc-small` | Ready |
| 07 | [Joystick XY i gałka PS2](07-joystick-xy-and-ps2-pad.md) | Inputs | `joystick-xy`, `ps2-joystick` | Ready |
| 08 | [Enkoder obrotowy](08-rotary-encoder.md) | Inputs | `rotary-encoder` | Ready |
| 09 | [Klawiatura matrycowa 4×4](09-keypad-4x4.md) | Inputs | `keypad-4x4` | Ready |
| 10 | [Czujniki przechyłu, drgań, wstrząsów i zderzenia](10-motion-shock-tilt-switches.md) | Inputs | `tilt-switch`, `magic-light-cup`, `vibration-switch`, `knock-sensor`, `impact-sensor` | Ready |
| 11 | [Kontaktrony i czujniki Halla](11-magnetic-hall-and-reed-sensors.md) | Inputs | `reed-switch-mini`, `reed-switch-large`, `hall-switch`, `hall-magnetic`, `hall-linear`, `hall-analog` | Ready |
| 12 | [Czujnik dotyku i czujniki optyczne IR](12-touch-and-optical-ir-sensors.md) | Inputs | `touch-metal`, `optical-break`, `obstacle-ir`, `line-tracker-module` | Ready |
| 13 | [Diody RGB, dwukolorowe i samo-migająca](13-rgb-and-dual-color-leds.md) | Outputs | `rgb-led-cc`, `rgb-led-module`, `rgb-led-smd`, `led-dual-3mm-cc`, `led-dual-color`, `led-blink-auto` | Ready |
| 14 | [Buzzery aktywne i pasywne](14-buzzers-active-and-passive.md) | Outputs | `buzzer-module`, `buzzer-active`, `buzzer-passive-small` | Ready |
| 15 | [Przekaźnik 1-kanałowy](15-relay-1ch-switching.md) | Outputs | `relay-1ch` | Ready |
| 16 | [Rejestr przesuwny 74HC595](16-74hc595-shift-register.md) | Outputs | `74hc595` | Ready |
| 17 | [Laser i zdalne sterowanie IR](17-laser-and-ir-remote.md) | Outputs | `laser-module`, `ir-transmitter`, `ir-receiver`, `ir-remote` | Ready |
| 18 | [Wyświetlacze 7-segmentowe (1- i 4-cyfrowe)](18-seven-segment-displays.md) | Displays | `7seg-1digit`, `7seg-common-cathode`, `7seg-4digit` | Ready |
| 19 | [Matryca LED 8×8 (MAX7219)](19-led-matrix-8x8-max7219.md) | Displays | `led-matrix-8x8` | Ready |
| 20 | [Wyświetlacze I2C: LCD 1602 i OLED 128×32](20-lcd1602-and-oled-i2c.md) | Displays | `lcd1602-i2c`, `lcd128x32-i2c` | Ready |
| 21 | [Czujniki światła (LDR), płomienia i dźwięku](21-light-flame-and-sound-sensors.md) | Sensors | `photoresistor`, `resistor-10k`, `flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity` | Ready |
| 22 | [Czujniki temperatury i wilgotności](22-temperature-and-humidity-sensors.md) | Sensors | `thermistor-10k`, `lm35`, `temp-sensor-module`, `ds18b20`, `dht-temp-humidity` | Ready |
| 23 | [Poziom wody, wilgotność gleby i ruch PIR](23-water-soil-and-pir-sensors.md) | Sensors | `water-sensor`, `soil-moisture`, `pir-motion` | Ready |
| 24 | [Czujnik ultradźwiękowy HC-SR04 i pulsometr](24-ultrasonic-hcsr04-and-pulse.md) | Sensors | `ultrasonic-hcsr04`, `pulse-sensor` | Ready |
| 25 | [Moduł zegara czasu rzeczywistego (RTC)](25-rtc-clock-module.md) | Buses | `rtc-module` | Ready |
| 26 | [6-osiowy żyroskop i akcelerometr MPU6050](26-gyro-mpu6050-i2c.md) | Buses | `gyro-module` | Ready |
| 27 | [Czytnik RFID RC522 i moduł karty SD (SPI)](27-rfid-rc522-and-sd-card-spi.md) | Buses | `rfid-rc522`, `rfid-card`, `rfid-key-fob`, `sd-card-module` | Ready |
| 28 | [Mikroserwo SG90 i silnik krokowy 28BYJ-48](28-servo-sg90-and-stepper-28byj48.md) | Motion | `servo-sg90`, `stepper-28byj-48`, `uln2003-stepper-driver` | Ready |
| 29 | [Sterownik L298N, silniki TT i Sensor Shield V5](29-l298n-tt-motors-and-shield.md) | Motion | `l298n-motor-driver`, `gear-motor-tt`, `tire-tt`, `encoder-disc-tt`, `sensor-shield-v5` | Ready |
| 30 | [ESP32 DevKit (Wi-Fi / BLE i 3,3 V)](30-esp32-devkit-wireless.md) | Wireless | `esp32-devkit` | Ready |

## Narzędzia

Lutownica i drukarka 3D — opcjonalne rozszerzenia **Lutowanie** / **Druk 3D** w późniejszych lekcjach; na 01–03 nie są wymagane.
