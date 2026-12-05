# Liniowy czujnik Halla

## Podstawowe informacje

- Nazwa: analogowy, liniowy czujnik Halla.
- Model: moduł z zestawu, osobny od cyfrowego `hall-switch`. Nadruk bywa podobny do `hall-analog`. Odróżniasz je pomiarem, nie nazwą na naklejce.
- Typ: sensor.
- Zastosowanie: siła i znak pola magnesu, nie tylko fakt „magnes jest”.
- Zasada działania: napięcie na AO rośnie albo maleje proporcjonalnie do składowej pola. Bez magnesu siedzi w okolicy połowy zasilania.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Wyjście spoczynkowe | około 2,5 V, czyli `analogRead` około 512 |
| Interfejs | AO analogowe. DO tylko wtedy, gdy płytka ma komparator |
| Czułość | zależy od układu na płytce. Traktuj odczyt jako względny, dopóki nie zmierzysz znanym magnesem |

## Budowa i pinout

![Liniowy Hall: VCC, AO, GND](../images/hall-linear-pinout.svg)

Szukaj pinu AO albo S. To jest napięcie, które przykładasz do A0. Pin cyfrowy, jeśli jest, to próg komparatora i gubi informację o sile pola.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC albo + | zasilanie 5 V |
| AO | napis AO albo S | napięcie proporcjonalne do pola |
| GND | napis GND albo − | masa |

## Zasada działania, krok po kroku

1. Bez magnesu AO stoi przy połowie VCC.
2. Jeden biegun podnosi napięcie, drugi je obniża.
3. Im bliżej i im silniejszy magnes, tym dalej od 512.

## Wzory

Na Uno, przy 5 V:

`volts = analogRead(A0) * 5.0 / 1024.0`

Odchylenie od 2,5 V jest proporcjonalne do pola. Znak mówi o biegunie. Przeliczenie na gausy wymaga czułości z karty układu, której płytka zwykle nie podaje. Do sterowania zostaw jednostki ADC.

## Schemat podłączenia

![Uno: A0 do AO](../images/hall-linear-wiring.svg)

AO do A0. Nie podawaj tego napięcia na pin cyfrowy, jeśli chcesz widzieć siłę pola.

| Arduino Uno | Liniowy czujnik Halla | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| A0 | AO | siła pola |

Okablowanie i schemat ideowy: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).

## Przykładowy kod

Interfejs to `analogRead`. Biblioteka nie jest potrzebna.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  int raw = analogRead(A0);
  Serial.println(raw - 512);
  delay(50);
}
```

Zero to brak magnesu. Liczba dodatnia i ujemna to dwa bieguny. Wartość rośnie, gdy magnes się zbliża. Stałe 0 albo stałe 1023 oznacza pin zasilania albo masy zamiast AO.

## Ograniczenia i problemy

- Silny magnes nasyca czujnik i odczyt staje przy skraju skali.
- Pole silnika i magnes głośnika obok przesuwają zero.
- Na ESP32 napięcie 5 V z AO jest za wysokie. Zasil moduł z 3,3 V albo podziel AO.

## Zastosowania

- Płynne sterowanie siłą zbliżenia magnesu.
- Rozróżnienie bieguna.

## Źródła

- Lekcja w tym repozytorium: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).
