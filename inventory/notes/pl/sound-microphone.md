# Mikrofon KY-038

## Podstawowe informacje

- Nazwa: drugi moduł mikrofonu w zestawie.
- Model: płytka klasy KY-038 z zestawu 45 czujników, osobna od `sound-sensor`.
- Typ: sensor.
- Zastosowanie: ten sam próg dźwięku, na innej płytce.
- Zasada działania: elektret, wzmacniacz, AO i zwykle DO. Potencjometr ustawia próg cyfrowy. Czułość bywa inna niż na module z zestawu Uno.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| Interfejs | AO i DO |
| Różnica | inna płytka niż `sound-sensor`. Progu nie przenosisz pokrętłem na ślepo |

## Budowa i pinout

![KY-038: VCC, GND, AO, DO](../images/sound-microphone-pinout.svg)

Napisy VCC, GND, AO, DO. Mikrofon to metalowa puszka z otworem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | 5 V |
| GND | napis GND | masa |
| AO | napis AO | poziom |
| DO | napis DO | próg |

## Zasada działania, krok po kroku

1. Dźwięk wychyla AO.
2. DO zgłasza przekroczenie progu.

## Schemat podłączenia

![Uno: A0 i D2](../images/sound-microphone-wiring.svg)

Jak `sound-sensor`: AO na A0, DO na D2.

| Arduino Uno | Mikrofon KY-038 | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | masa |
| A0 | AO | poziom |
| D2 | DO | próg |

Okablowanie i schemat ideowy: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).

## Przykładowy kod

Ten sam odczyt co przy `sound-sensor`.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(20);
}
```

Cisza koło połowy skali, klaśnięcie jako szpilka. Jeśli szpilki nie ma, kręć wzmocnieniem, o ile płytka je ma, albo zbliż źródło dźwięku.

## Ograniczenia i problemy

- Dwie płytki mikrofonowe z różnych zestawów nie mają tego samego zera.
- Nie nadaje się do nagrywania.

## Zastosowania

- Zapasowy czujnik klaśnięcia.

## Źródła

- Lekcja w tym repozytorium: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).
