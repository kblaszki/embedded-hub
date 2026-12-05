# Mały wiatrak DC

## Podstawowe informacje

- Nazwa: mały wiatrak na silniku DC.
- Model: śmigło na silniku klasy 130 z zestawu ESP32.
- Typ: aktuator.
- Zastosowanie: nadmuch, sygnał, że tranzystor naprawdę przełącza prąd.
- Zasada działania: to jest `dc-motor-130` ze śmigłem. Dwa przewody, kierunek od polaryzacji, włączanie przez S8050.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V na silnik, z osobnej szyny |
| Sterowanie | tranzystor NPN, PWM na bazie |
| Kierunek | śmigło ma jedną sensowną stronę nadmuchu. Odwrotna polaryzacja dmucha słabiej |

## Budowa i pinout

![Wiatrak: dwa przewody](../images/fan-dc-small-pinout.svg)

Dwa przewody. Czerwony zwykle plus, czarny minus, ale tani wiatrak bywa bez konsekwencji. Sprawdź, w którą stronę powietrze idzie mocniej.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| + | czerwony, jeśli jest | do zewnętrznych 5 V |
| − | czarny | do kolektora S8050 |

## Zasada działania, krok po kroku

1. Tranzystor puszcza prąd przez silnik.
2. Śmigło przepycha powietrze w stronę, którą narzuca kształt łopatek.
3. PWM zmniejsza średni prąd i słychać wolniejsze obroty.

## Schemat podłączenia

![S8050 włącza wiatrak](../images/fan-dc-small-wiring.svg)

Ten sam układ co `dc-motor-130` i `transistor-s8050`. Palce z dala od śmigła, zanim wgrasz szkic.

| Arduino Uno | Mały wiatrak DC | Uwagi |
| --- | --- | --- |
| D5 | baza S8050 | przez 1 kΩ |
| zewn. 5V | + | plus wiatraka |
| kolektor | − | klucz |
| GND | emiter | wspólna masa |

Okablowanie i schemat ideowy: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).

## Przykładowy kod

Ten sam PWM co przy gołym silniku 130.

```cpp
void setup() {
  pinMode(5, OUTPUT);
  analogWrite(5, 200);
}

void loop() {}
```

Powietrze z przodu śmigła znaczy, że polaryzacja jest ta lepsza. Słaby ciąg przy ciepłym silniku to odwrotne przewody. Brak ruchu to układ tranzystora, nie śmigło.

## Ograniczenia i problemy

- Łopatka kaleczy palec i zrywa przewód, gdy zahaczy o kabel.
- Trzymanie śmigła przy włączonym zasilaniu to prąd zwarciowy silnika.

## Zastosowania

- Nadmuch na radiator.
- Ćwiczenie klucza NPN.

## Źródła

- Lekcja w tym repozytorium: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).
