# Lekcja 22 — Czujniki temperatury i wilgotności (NTC, LM35, DS18B20, DHT)

| Pole | Wartość |
|------|---------|
| **Stage** | Sensors |
| **Etap (PL)** | Czujniki |
| **Status** | Ready |
| **Parts focus** | `thermistor-10k`, `lm35`, `temp-sensor-module`, `ds18b20`, `dht-temp-humidity` |

## Podgląd komponentów

| <img src="../../../inventory/images/thermistor-10k.jpg" width="110" alt="thermistor-10k" /> | <img src="../../../inventory/images/lm35.jpg" width="110" alt="lm35" /> | <img src="../../../inventory/images/temp-sensor-module.jpg" width="110" alt="temp-sensor-module" /> | <img src="../../../inventory/images/ds18b20.jpg" width="110" alt="ds18b20" /> | <img src="../../../inventory/images/dht-temp-humidity.jpg" width="110" alt="dht-temp-humidity" /> |
|:---:|:---:|:---:|:---:|:---:|
| `thermistor-10k` | `lm35` | `temp-sensor-module` | `ds18b20` | `dht-temp-humidity` |

## Cel

Porównać wszystkie **pięć** czujników temperatury i wilgotności z inwentarza na trzech różnych interfejsach — **analogowym** (`lm35`, `thermistor-10k`, `temp-sensor-module`), **cyfrowym 1-Wire** (`ds18b20`) oraz **protokole DHT** (`dht-temp-humidity`) — uniknąć klasycznego spalenia odwrotnie wpiętego LM35 i zbudować termometr z alarmem przegrzania na LED `D8` na Arduino Uno.

## Kryteria sukcesu

- [ ] Przed podaniem zasilania sprawdzasz pinout `lm35` od płaskiej strony (`Lewy = 5V`, `Środek = VOUT`, `Prawy = GND`), żeby się nie przegrzał.
- [ ] Wiesz, że goły `ds18b20` wymaga **rezystora pull-up 4,7 kΩ** między `DQ` a `5V` i podaje skalibrowaną fabrycznie temperaturę ±0,5 °C.
- [ ] Odczytujesz stabilną temperaturę (i wilgotność z `dht-temp-humidity`) w Serial Monitorze, a powyżej 28 °C zapala się LED na `D8`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/lm35.jpg" width="48" alt="lm35" /> <img src="../../../inventory/images/thermistor-10k.jpg" width="48" alt="thermistor-10k" /> | 1 | Dowolny czujnik temperatury / wilgotności z zestawu | `lm35`, `thermistor-10k` (+ `resistor-10k`), `temp-sensor-module`, `ds18b20`, `dht-temp-humidity` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Dioda LED 5 mm + rezystor 220 Ω *(alarm przegrzania)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### Porównanie wszystkich 5 czujników termicznych w inwentarzu

| `parts.yaml` id | Interfejs i pin | Przeliczenie / Protokół | Dokładność i pułapki |
|-----------------|-----------------|-------------------------|----------------------|
| `lm35` (TO-92) | Analog **`A0`** | Liniowo **10 mV / °C** (`250 mV = 25,0 °C`) → `tempC = (adc * 500.0) / 1024.0` | ±0,5 °C. **Płaską ścianką do siebie: Lewy=5V, Środek=A0, Prawy=GND** — odwrotnie = parzy w 2 s! |
| `thermistor-10k` + `resistor-10k` | Analog **`A0`** | Nieliniowy NTC (`10 kΩ @ 25 °C`, Beta ≈ 3950); rezystancja **maleje** ze wzrostem temp. | Wymaga dzielnika 10 kΩ i wzoru Beta / Steinharta-Harta. |
| `temp-sensor-module` (KY-013 / KY-028) | Analog **`A0`** (+ opcja `DO`) | Gotowy NTC + rezystor 10 kΩ na płytce PCB | Uwaga: część płytek KY-013 ma zamienione opisy `S` i `−`! |
| `ds18b20` (1-Wire) | Cyfrowy **`D4`** | Magistrala Dallas **1-Wire** (`OneWire` + `DallasTemperature`). Wiele sztuk na 1 pinie! | ±0,5 °C (-55 do +125 °C). Goły TO-92 wymaga **4,7 kΩ** `DQ → 5V` (moduły PCB mają go wlutowany). |
| `dht-temp-humidity` (DHT11 / DHT22) | Cyfrowy **`D2`** | Protokół 1-przewodowy (`DHT sensor library` Adafruit) | Mierzy **Temp °C + Wilgotność %RH**. Odczytuj nie częściej niż co **2 sekundy**! |

## Okablowanie

![Schemat: czujniki temperatury (LM35/NTC na A0, DS18B20 na D4, DHT na D2) oraz LED alarmowa na D8](../images/wiring/22-temperature-and-humidity-sensors.svg)

| Czujnik | Uno `VCC` | Uno `GND` | Pin sygnałowy Uno | Dodatkowy element |
|---------|-----------|-----------|-------------------|-------------------|
| `lm35` *(płaska strona do Ciebie)* | Lewa nóżka → `5V` | Prawa nóżka → `GND` | Środkowa → **`A0`** | Brak |
| `thermistor-10k` / `temp-sensor-module` | `5V` | `GND` | Środek / `AO` → **`A0`** | `resistor-10k` dla gołego |
| `ds18b20` | `5V` | `GND` | `DQ` → **`D4`** | 4,7 kΩ `D4 → 5V` dla gołego |
| `dht-temp-humidity` | `5V` | `GND` | `DATA` / `S` → **`D2`** | Pull-up na płytce 3-pin |
| LED alarmowa (`led-5mm`) | — | Katoda → `GND` | **`D8`** → `220 Ω` → Anoda | Świeci, gdy `T > 28 °C` |

## Schemat ideowy

![Schemat ideowy — Lekcja 22 — Czujniki temperatury i wilgotności (NTC, LM35, DS18B20, DHT)](../images/schematics/pl/22-temperature-and-humidity-sensors.png)

## Minimalny szkic (bez bibliotek: `lm35` na `A0` + LED przegrzania na `D8`)

```cpp
// Lesson 22 - LM35 linear analog thermometer on A0 + overheat LED on D8
// (See notes below for 3-line DS18B20 or DHT11/DHT22 swap!)
constexpr uint8_t LM35_PIN = A0;
constexpr uint8_t LED_PIN  = 8;
constexpr float   ALERT_C  = 28.0f;

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  // Average 16 samples to cancel ADC jitter (~0.5 C per raw step)
  long sum = 0;
  for (uint8_t i = 0; i < 16; i++) { sum += analogRead(LM35_PIN); delay(5); }
  float avgAdc = sum / 16.0f;

  // 5.0 V / 1024 steps = 4.883 mV/step; LM35 = 10 mV/degC -> * 500.0 / 1024.0
  float tempC = (avgAdc * 500.0f) / 1024.0f;

  digitalWrite(LED_PIN, (tempC >= ALERT_C) ? HIGH : LOW);
  Serial.print("Temp = "); Serial.print(tempC, 1); Serial.println(" C");
  delay(500);
}
```

> **Zamiana na `dht-temp-humidity` na `D2`:** zainstaluj **DHT sensor library** (Adafruit), dopisz `#include <DHT.h>`, utwórz `DHT dht(2, DHT11);` *(zmień na `DHT22`, jeśli obudowa jest biała, a nie niebieska!)*, wywołaj `dht.begin()` i czytaj `dht.readTemperature()` oraz `dht.readHumidity()` co `2000 ms` (sprawdzając `isnan()`!).
>
> **Zamiana na `ds18b20` na `D4`:** zainstaluj **OneWire** + **DallasTemperature**, utwórz `OneWire ow(4); DallasTemperature ds(&ow);`, wywołaj `ds.requestTemperatures(); float t = ds.getTempCByIndex(0);`. Wynik `-127.0 °C` oznacza brak pull-upu 4,7 kΩ lub złe podłączenie!

## Częste błędy

- **Odwrotne wpięcie `lm35`:** natychmiast robi się gorący — natychmiast odłącz USB i sprawdź płaską stronę obudowy!
- **Odczytywanie `dht-temp-humidity` częściej niż co 2 s:** zwraca `NaN`.
- **`-127.00 °C` z `ds18b20`:** magistrala 1-Wire nie wykryła układu (brak rezystora 4,7 kΩ, zamienione kable lub inny pin niż `D4`).

## Weryfikacja

1. Temperatura pokojowa w Serial Monitorze wynosi realistycznie ~20–26 °C.
2. Ściśnij delikatnie czujnik ciepłymi palcami → temperatura przekracza `28.0 °C` i zapala się LED na `D8`!

## Dalej

1. [23 — Czujniki poziomu wody, wilgotności gleby i ruchu PIR](23-water-soil-and-pir-sensors.md) — ochrona sond przed korozją i wykrywanie ruchu.

---

### Zobacz też

Opcjonalnie: [projects/08-lcd-sensors](../../../projects/08-lcd-sensors/).

---

**Dostępne też:** [English](../en/22-temperature-and-humidity-sensors.md)
