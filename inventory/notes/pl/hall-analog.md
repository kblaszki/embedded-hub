# Analogowy czujnik Halla

## Podstawowe informacje

- Nazwa: analogowy moduł Halla.
- Model: druga płytka analogowa z zestawu, obok `hall-linear`. Nadruk bywa mylący. Ten, który na A0 daje około 512 bez magnesu i rozjeżdża się na boki po przyłożeniu bieguna, jest analogowy.
- Typ: sensor.
- Zastosowanie: pomiar względnej siły pola, tak jak `hall-linear`.
- Zasada działania: napięcie wyjściowe przesuwa się wokół połowy zasilania zgodnie ze składową pola. To nie jest styk.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Spoczynek | około połowy VCC |
| Interfejs | analogowy AO albo S |
| Różnica wobec hall-linear | osobna płytka w zestawie. Czułość porównujesz magnesem, nie nazwą |

## Budowa i pinout

![Analogowy Hall: VCC, S, GND](../images/hall-analog-pinout.svg)

Na płytce trzy piny: zasilanie, sygnał, masa. Sygnał bywa opisany S, nie AO. Mierzysz go na A0.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| S | środkowy, napis S albo AO | napięcie pola |
| GND | napis − albo GND | masa |

## Zasada działania, krok po kroku

1. W spoczynku odczyt ADC siedzi koło 512.
2. Magnes od jednej strony podnosi odczyt, od drugiej obniża.
3. Odległość zmienia wartość płynnie, aż do nasycenia.

## Schemat podłączenia

![Uno: A0 do S](../images/hall-analog-wiring.svg)

S do A0. Wspólna masa jest obowiązkowa, inaczej „połowa zasilania” pływa.

| Arduino Uno | Analogowy czujnik Halla | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| A0 | S | napięcie pola |

Okablowanie i schemat ideowy: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).

## Przykładowy kod

Ten sam odczyt co przy `hall-linear`. Biblioteka nie jest potrzebna.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println(analogRead(A0));
  delay(50);
}
```

Około 512 to brak magnesu. Odejście w górę albo w dół to biegun. Jeśli odczyt jest tylko 0 albo 1, to podłączyłeś wyjście cyfrowe innej płytki.

## Ograniczenia i problemy

- Bez etykiety łatwo pomylić tę płytkę z `hall-linear`. Zapisz, która jest która, po pierwszym pomiarze.
- Wyjście 5 V nie wchodzi w GPIO ESP32.
- Nasycenie przy silnym magnesie wygląda jak zacięty odczyt.

## Zastosowania

- Oś analogowa sterowana magnesem.
- Porównanie dwóch płytek Halla z zestawu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).
