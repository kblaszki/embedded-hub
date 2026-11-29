# Lekcja 25 — Moduł zegara czasu rzeczywistego RTC (DS1302 / DS3231)

| Pole | Wartość |
|------|---------|
| **Stage** | Buses |
| **Etap (PL)** | Magistrale |
| **Status** | Ready |
| **Parts focus** | `rtc-module` |

## Podgląd komponentów

| <img src="../../../inventory/images/rtc-module.jpg" width="110" alt="rtc-module" /> |
|:---:|
| `rtc-module` |

## Cel

Rozpoznać układ na swoim `rtc-module` (**DS1302** 3-przewodowy vs **DS3231** I2C — mają inne piny i biblioteki!), podtrzymywać dokładną datę i godzinę przy braku zasilania dzięki baterii CR2032, uniknąć klasycznego błędu „cofania zegara przy każdym resecie” oraz sterować harmonogramem diody LED (`D8`) na Arduino Uno.

## Kryteria sukcesu

- [ ] Odczytujesz oznaczenie czarnego układu na `rtc-module`, aby odróżnić **DS1302** (`CLK`, `DAT`, `RST`) od **DS3231** (`SDA`, `SCL`, I2C `0x68`).
- [ ] Znasz **zasadę warunkowego ustawiania czasu** (lub dwóch wgrań), żeby po odłączeniu USB zegar biegł dalej, a nie cofał się do czasu kompilacji.
- [ ] Serial Monitor wypisuje `RRRR-MM-DD GG:MM:SS`, a zegar zachowuje aktualny czas po 15-sekundowym odłączeniu zasilania.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rtc-module.jpg" width="48" alt="rtc-module" /> | 1 | Moduł zegara RTC (z baterią pastylkową CR2032) | `rtc-module` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Dioda LED 5 mm + rezystor 220 Ω *(wskaźnik harmonogramu)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [20 — Wyświetlacze LCD 1602 i OLED 128×32 na magistrali I2C](20-lcd1602-and-oled-i2c.md)

## Pojęcia

### Najpierw sprawdź układ na swoim `rtc-module`! (DS1302 vs DS3231)

| Cecha | **DS1302** *(najczęstszy w Kit 01)* | **DS3231** *(płytka ZS-042 I2C)* |
|-------|-------------------------------------|----------------------------------|
| Opisy pinów | `VCC`, `GND`, **`CLK`**, **`DAT`**, **`RST`** (5 pinów) | `VCC`, `GND`, **`SDA`**, **`SCL`** (+ `SQW`, `32K`) |
| Interfejs | 3-przewodowy szeregowy (dowolne 3 piny cyfrowe) | **I2C** (`A4` SDA, `A5` SCL, stały adres **`0x68`**) |
| Dokładność | ~±2–5 s/dobę (zewnętrzny srebrny kwarc 32,768 kHz) | ±2 ppm (~1 min/rok, z kompensacją temperatury!) |
| Biblioteka Arduino | **`Rtc by Makuna`** (`ThreeWire.h` + `RtcDS1302.h`) | **`RTClib`** od Adafruit (`Wire.h` + `RTClib.h`) |

- **Dlaczego `millis()` nie wystarcza?** Arduino Uno zeruje `millis()` przy każdym resecie i pływa o minuty dziennie. Zegar RTC tyka z własnego kwarcu 32,768 kHz zasilanego baterią CR2032 przez **lata** po odłączeniu Arduino!

## Okablowanie

![Schemat: moduł zegara RTC DS1302 na D5/D6/D7 (oraz wariant DS3231 I2C A4/A5) z LED alarmową na D8](../images/wiring/25-rtc-clock-module.jpg)

| Arduino Uno | **DS1302** (`rtc-module`) | **DS3231** *(wariant I2C)* |
|-------------|---------------------------|----------------------------|
| `5V` | `VCC` | `VCC` |
| `GND` | `GND` | `GND` |
| `D6` | `CLK` / `SCLK` | *(nieużywany)* |
| `D7` | `DAT` / `I/O` | *(nieużywany)* |
| `D5` | `RST` / `CE` | *(nieużywany)* |
| `A4` / `A5` | *(nieużywane)* | `SDA` / `SCL` (I2C `0x68`) |
| `D8` | `220 Ω` → LED alarmowa → `GND` | `220 Ω` → LED alarmowa → `GND` |

## Schemat ideowy

![Schemat ideowy — Lekcja 25 — Moduł zegara czasu rzeczywistego RTC (DS1302 / DS3231)](../images/schematics/pl/25-rtc-clock-module.png)

## Minimalny szkic (DS1302 z `Rtc by Makuna` + LED co minutę)

```cpp
// Lesson 25 - DS1302 RTC (CLK=D6, DAT=D7, RST=D5) + Alarm LED on D8
// Install via Arduino Library Manager: "Rtc by Makuna"
#include <ThreeWire.h>
#include <RtcDS1302.h>

constexpr uint8_t RTC_DAT = 7;
constexpr uint8_t RTC_CLK = 6;
constexpr uint8_t RTC_RST = 5;
constexpr uint8_t LED_PIN = 8;

ThreeWire myWire(RTC_DAT, RTC_CLK, RTC_RST);
RtcDS1302<ThreeWire> rtc(myWire);

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
  rtc.Begin();

  RtcDateTime compiled(__DATE__, __TIME__);
  if (rtc.GetIsWriteProtected()) rtc.SetIsWriteProtected(false);
  if (!rtc.GetIsRunning())       rtc.SetIsRunning(true);

  // Only updates RTC if battery was lost or RTC clock lags behind compile time!
  if (!rtc.IsDateTimeValid() || rtc.GetDateTime() < compiled) {
    Serial.println("Setting RTC to PC compile time...");
    rtc.SetDateTime(compiled);
  }
}

void loop() {
  RtcDateTime now = rtc.GetDateTime();
  char buf[24];
  snprintf(buf, sizeof(buf), "%04u-%02u-%02u %02u:%02u:%02u",
           now.Year(), now.Month(), now.Day(),
           now.Hour(), now.Minute(), now.Second());
  Serial.println(buf);

  // Example schedule: blink LED for 5 seconds at the start of every minute
  digitalWrite(LED_PIN, (now.Second() < 5) ? HIGH : LOW);
  delay(1000);
}
```

> **Masz wariant DS3231 I2C?** Podepnij `A4 → SDA`, `A5 → SCL`, zainstaluj **RTClib** (Adafruit), wywołaj `rtc.begin()` i ustaw czas warunkowo przez `if (rtc.lostPower()) rtc.adjust(DateTime(F(__DATE__), F(__TIME__)));`.

## Częste błędy

- **Bezwarunkowe wywołanie `rtc.SetDateTime(compiled)` w `setup()`:** każde odłączenie zasilania cofa zegar do chwili kompilacji! Zawsze chroń je warunkiem (lub zakomentuj przy drugim wgraniu).
- **Brak baterii lub odwrotna polaryzacja CR2032:** płaska strona `+` musi być **DO GÓRY**; bez niej po restarcie data wraca do `2000-01-01`.
- **Zamienione `DAT` i `CLK` w DS1302:** Serial pokazuje `2000-00-00 00:00:00` lub `2165-165-165`!

## Weryfikacja

1. Wgraj szkic → Serial Monitor pokazuje dzisiejszą datę i godzinę co sekundę, a LED `D8` zapala się na 5 sekund na początku każdej minuty (`00..04`).
2. Odłącz USB od Uno na 15 sekund i podłącz ponownie → zegar na baterii przesunął się dokładnie o 15 sekund do przodu!

## Dalej

1. [26 — 6-osiowy żyroskop i akcelerometr MPU6050 (I2C)](26-gyro-mpu6050-i2c.md) — pomiar przechyłu i prędkości kątowej.

---

**Dostępne też:** [English](../en/25-rtc-clock-module.md)
