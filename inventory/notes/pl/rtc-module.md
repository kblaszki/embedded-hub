# RTC DS1302 / DS3231

## Podstawowe informacje

- Nazwa: zegar czasu rzeczywistego.
- Model: w zestawie Uno najczęściej DS1302, trzy przewody. Płytka z napisem DS3231 to inny układ, I2C, adres 0x68. Czytasz oznaczenie kości, zanim wybierzesz bibliotekę.
- Typ: zegar.
- Zastosowanie: godzina, która przeżywa reset i zanik USB, dopóki bateria pastylkowa jest dobra.
- Zasada działania: układ liczy sekundy sam. Mikrokontroler tylko odczytuje rejestry. Bez baterii każdy reset wraca do zera albo do daty, którą wpisałeś w `setup` bez warunku.
- Producent: moduł z zestawu. Marka zależy od kości na płytce.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V na typowej płytce zestawu. Sam DS3231 jest 3,3 V, ale moduł ZS-042 ma stabilizator |
| DS1302 | CLK, DAT, RST. Nie I2C |
| DS3231 | I2C 0x68, SDA i SCL |
| Bateria | CR2032. Bez niej czas umiera z zasilaniem |
| Dokładność | DS1302 płynie minuty na miesiąc. DS3231 typowo dużo mniej, bo ma kompensację temperatury |

## Budowa i pinout

![DS1302: VCC, GND, CLK, DAT, RST](../images/rtc-module-pinout.svg)

DS1302: piny VCC, GND, CLK, DAT, RST. DS3231: VCC, GND, SDA, SCL, czasem SQW. Bateria wsuwa się plusem do góry, zgodnie z rysunkiem na koszyku.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | 5 V |
| GND | napis GND | masa |
| CLK | tylko DS1302 | zegar, D6 |
| DAT | tylko DS1302 | dane, D7 |
| RST | tylko DS1302, napis RST albo CE | wybór układu, D5 |
| SDA | tylko DS3231 | A4 |
| SCL | tylko DS3231 | A5 |

## Zasada działania, krok po kroku

1. Po włączeniu czytasz czas z układu.
2. Jeśli rok jest 2000 albo czas jest zerem, a bateria jest nowa, raz ustawiasz datę i potem tego nie powtarzasz przy każdym `setup`.
3. Kolejne starty tylko czytają.

## Schemat podłączenia

![Uno: D6 CLK, D7 DAT, D5 RST](../images/rtc-module-wiring.svg)

Poniżej jest DS1302, bo taką kostkę ma większość zestawu Uno. DS3231 podłączasz jak każdy I2C: SDA do A4, SCL do A5.

| Arduino Uno | RTC DS1302 / DS3231 | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | masa |
| D6 | CLK | DS1302 |
| D7 | DAT | DS1302 |
| D5 | RST | DS1302 |

Okablowanie i schemat ideowy: [lekcja 25](/pl/components/25-rtc-clock-module/).

## Przykładowy kod

Dla DS1302 biblioteka Rtc by Makuna. Zamiana DAT z CLK daje datę w stylu 2165-165-165 albo same zera. Dla DS3231 używasz RTClib i `RTC_DS3231`, nie tego szkicu.

```cpp
#include <ThreeWire.h>
#include <RtcDS1302.h>

ThreeWire link(7, 6, 5);
RtcDS1302<ThreeWire> rtc(link);

void setup() {
  Serial.begin(9600);
  rtc.Begin();
  if (!rtc.IsDateTimeValid()) {
    rtc.SetDateTime(RtcDateTime(__DATE__, __TIME__));
  }
}

void loop() {
  RtcDateTime now = rtc.GetDateTime();
  Serial.println(now.Hour());
  delay(1000);
}
```

Godzina, która rośnie co sekundę i przeżywa reset USB, znaczy, że bateria i piny są dobre. Godzina, która po resecie wraca do chwili kompilacji, znaczy, że `SetDateTime` stoi w `setup` bez warunku albo bateria jest pusta.

## Ograniczenia i problemy

- DS1302 i DS3231 nie dzielą pinów ani biblioteki.
- DS3231 na 0x68 koliduje z MPU6050 na tym samym adresie.
- Bateria włożona odwrotnie nie trzyma czasu i czasem nie wchodzi do koszyka.

## Zastosowania

- Znacznik czasu w logu na karcie SD.
- Alarm o stałej godzinie.

## Źródła

- Lekcja w tym repozytorium: [lekcja 25](/pl/components/25-rtc-clock-module/).
