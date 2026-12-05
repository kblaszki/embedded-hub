# ESP32 DevKit

## Podstawowe informacje

- Nazwa: płytka z modułem ESP32.
- Model: klasa DevKit z zestawu Keyestudio, moduł WROOM, logika 3,3 V.
- Typ: płytka sterująca.
- Zastosowanie: to, co Uno, plus Wi-Fi, przy napięciu 3,3 V.
- Zasada działania: piny GPIO pracują na 3,3 V. ADC mierzy do 3,3 V. Pin 5 V na płytce, jeśli jest, to zasilanie z USB, nie poziom logiczny. Sygnał 5 V z czujnika wymaga dzielnika, zanim dotknie GPIO.
- Producent: płytka z zestawu. Układ to ESP32.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Logika | 3,3 V. Powyżej tego pin ulega uszkodzeniu |
| Zasilanie z USB | 5 V na szynie USB, stabilizator do 3,3 V na module |
| I2C w tych notatkach | GPIO21 SDA, GPIO22 SCL |
| ADC przy Wi-Fi | GPIO34 jest tylko wejściem i zostaje użyteczny |
| Prąd pinu | mały, rzędu 10–20 mA. Dioda przez 220 Ω tak. Silnik nie |
| Dzielnik z 5 V | 1 kΩ od sygnału do GPIO i 2 kΩ z GPIO do masy daje około 3,3 V |

## Budowa i pinout

![ESP32: 3V3, GND, GPIO](../images/esp32-devkit-pinout.svg)

Dwa rzędy pinów. Napisy GPIO nie są kolejnymi numerami D z Uno. GPIO34, GPIO35, GPIO36 i GPIO39 są tylko wejściami. Nie mają pull-upu wewnętrznego i nie będą wyjściem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 3V3 | napis 3V3 | wyjście 3,3 V dla czujników |
| 5V / VIN | przy USB | zasilanie płytki, nie logika |
| GND | kilka pinów | masa |
| GPIO21 | lewa albo prawa listwa, według nadruku | SDA |
| GPIO22 | obok | SCL |
| GPIO23 | wyjście | przykładowa dioda |
| GPIO34 | tylko IN | ADC |

## Zasada działania, krok po kroku

1. Wgrywasz szkic po USB, z wybraną płytką ESP32 w IDE.
2. Wyjście trzyma maksymalnie 3,3 V.
3. Wejście z czujnika 5 V przechodzi przez dzielnik.

## Wzory

Dzielnik z sygnału 5 V: 1 kΩ od czujnika do GPIO, 2 kΩ od GPIO do masy.

`Vgpio = 5.0 * 2000 / (1000 + 2000) ≈ 3.3 V`

Bez dzielnika pin dostaje 5 V.

## Schemat podłączenia

![GPIO23 do diody](../images/esp32-devkit-wiring.svg)

Dioda próby: GPIO23, 220 Ω, anoda, katoda do GND. Czujnik 3,3 V, OLED i MPU6050 biorą zasilanie z 3V3.

| Arduino Uno | ESP32 DevKit | Uwagi |
| --- | --- | --- |
| GPIO23 | anoda LED | przez 220 Ω |
| GND | katoda | masa |
| 3V3 | VCC czujnika 3,3 V | nie podawaj tu 5 V |

Okablowanie i schemat ideowy: [lekcja 30](/pl/components/30-esp32-devkit-wireless/).

## Przykładowy kod

Ten sam `digitalWrite`, inne numery pinów. `LED_BUILTIN` na klonie bywa innym GPIO. Tu jest jawne 23.

```cpp
constexpr uint8_t PIN_LED = 23;

void setup() { pinMode(PIN_LED, OUTPUT); }

void loop() {
  digitalWrite(PIN_LED, HIGH);
  delay(200);
  digitalWrite(PIN_LED, LOW);
  delay(200);
}
```

Dioda na GPIO23 mruga. Dioda na płytce, jeśli jest, może być na innym numerze i nie musi mrugać razem z nią. Czujnik 5 V podłączony wprost, który po chwili milknie, dostał się na pin bez dzielnika.

## Ograniczenia i problemy

- GPIO tylko wejściowe nie wystawią HIGH, choć szkic się skompiluje.
- Uno `D2` nie istnieje. Przenosisz numer, nie wtyczkę w to samo miejsce na listwie.
- Wi-Fi podnosi pobór prądu. Pin 3V3 z Uno nie zasili tej płytki.
- Część pinów przy starcie wypisuje log albo mruga. Nie wieszaj na nich przekaźnika bez sprawdzenia.

## Zastosowania

- Czujnik i strona WWW w jednym szkicu.
- I2C z OLED i MPU6050 na 3,3 V bez dzielnika.

## Źródła

- Lekcja w tym repozytorium: [lekcja 30](/pl/components/30-esp32-devkit-wireless/).
