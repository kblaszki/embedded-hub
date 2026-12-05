# DHT11 / DHT22

## Podstawowe informacje

- Nazwa: cyfrowy czujnik temperatury i wilgotności.
- Model: DHT11 albo DHT22 na płytce z zestawu. Niebieska obudowa to zwykle DHT11, biała to zwykle DHT22.
- Typ: sensor.
- Zastosowanie: temperatura i wilgotność względna w stacji pogodowej, w alarmie przegrzania, w szklarni.
- Zasada działania: czujnik nie jest wejściem analogowym. Na jednej linii danych odmierza własne impulsy i oddaje dwa wyniki: stopnie Celsjusza i procent wilgotności.
- Producent: moduł zgodny z DHT. Zestawy nie podają jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V na płytce modułu. Sam czujnik bywa też na 3,3 V |
| Pobór prądu | około 1–2,5 mA w trakcie pomiaru |
| Zakres DHT11 | typowo 0–50 °C i 20–80 %RH |
| Zakres DHT22 | typowo −40–80 °C i 0–100 %RH |
| Dokładność DHT11 | typowo ±2 °C i ±5 %RH |
| Dokładność DHT22 | typowo ±0,5 °C i ±2–5 %RH |
| Interfejs | jeden pin danych, protokół czasowy DHT |
| Okres pomiaru | nie częściej niż co 2 s |

## Budowa i pinout

![Pinout DHT: VCC, DATA, GND](../images/dht-temp-humidity-pinout.svg)

Na płytce trzy piny w rzędzie. Nazwy są nadrukowane: zwykle VCC, DATA (albo S) i GND. Pull-up linii danych jest już na module. Goły czujnik bez płytki potrzebuje 10 kΩ między DATA a VCC.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | skrajny, napis VCC albo + | zasilanie +5 V |
| DATA | środkowy, napis S albo DATA | dwukierunkowa linia danych |
| GND | skrajny naprzeciw VCC | masa wspólna z płytką |

Zły typ w kodzie (DHT11 zamiast DHT22) daje liczby, które wyglądają wiarygodnie, a są przesunięte.

## Zasada działania, krok po kroku

1. Mikrokontroler ściąga DATA w dół na co najmniej 1 ms, potem puszcza linię.
2. Czujnik odpowiada własnym impulsem i wysyła 40 bitów: wilgotność, temperatura i suma kontrolna.
3. Biblioteka składa z tego stopnie i procenty. Sam `digitalRead` w pętli tego nie zrobi, bo szczeliny są rzędu mikrosekund.
4. Po odczycie czujnik musi odpocząć. Następny pomiar najwcześniej po 2 s.

## Schemat podłączenia

![Uno: D2 do DATA](../images/dht-temp-humidity-wiring.svg)

Na Uno linia danych wchodzi wprost w pin cyfrowy. Na ESP32 ten sam pin jest na 3,3 V i też działa, o ile moduł wstaje z 3,3 V. Gdy zostawisz zasilanie 5 V, sprawdź, czy DATA nie wychodzi na 5 V.

| Arduino Uno | DHT11 / DHT22 | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2, wejście | DATA | protokół DHT |

Okablowanie i schemat ideowy: [lekcja 22](/pl/components/22-temperature-and-humidity-sensors/).

## Przykładowy kod

Interfejs to jeden pin GPIO, bez I2C i SPI. Potrzebna jest biblioteka DHT sensor library (Adafruit) oraz jej zależność Adafruit Unified Sensor. W konstruktorze podajesz DHT11 albo DHT22 zgodnie z obudową.

```cpp
#include <DHT.h>

constexpr uint8_t DHT_PIN = 2;
DHT dht(DHT_PIN, DHT11);  // DHT22 when the housing is white

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  float t = dht.readTemperature();
  float h = dht.readHumidity();
  if (isnan(t) || isnan(h)) {
    Serial.println("nan");
  } else {
    Serial.print(t);
    Serial.print(" C  ");
    Serial.print(h);
    Serial.println(" %");
  }
  delay(2000);
}
```

`nan` oznacza, że impulsy się nie złożyły: zły pin, zły typ, za krótka przerwa albo brak pull-upu. Liczba to już stopnie i procenty, nic nie przeliczasz.

## Ograniczenia i problemy

- Odczyt częściej niż co 2 s zwraca starą wartość albo `nan`.
- DHT11 słabo widzi wilgotność poniżej 20 % i powyżej 80 %.
- Para, deszcz na płytce i oddech z bliska zawyżają wilgotność na długo.
- Przewód DATA dłuższy niż około metra zbiera zakłócenia i suma kontrolna pada.

## Zastosowania

- Stacja pogodowa na LCD.
- Alarm, gdy temperatura przekroczy 28 °C.
- Prosty higrometr do pomieszczenia.

## Źródła

- Lekcja w tym repozytorium: [lekcja 22](/pl/components/22-temperature-and-humidity-sensors/).
