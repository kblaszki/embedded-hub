# Mikrofon z regulacją

## Podstawowe informacje

- Nazwa: moduł mikrofonu z pokrętłem czułości.
- Model: płytka z zestawu 45 czujników, osobna od `sound-sensor` i `sound-microphone`.
- Typ: sensor.
- Zastosowanie: dobranie czułości pod ciche klaśnięcie albo głośny hałas.
- Zasada działania: pokrętło zmienia wzmocnienie albo próg. AO nadal jest napięciem, nie plikiem audio. Za duże wzmocnienie trzyma wyjście przy szynie.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| Regulacja | potencjometr na płytce |
| Interfejs | AO, często też DO |

## Budowa i pinout

![Mikrofon z czułością: VCC, GND, AO](../images/mic-sensitivity-pinout.svg)

Szukaj AO. Pokrętło ustaw w środku, zanim ocenisz, czy moduł żyje.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | 5 V |
| GND | napis GND | masa |
| AO | napis AO | sygnał |
| DO | jeśli jest | próg |

## Zasada działania, krok po kroku

1. Ustawiasz pokrętło w połowie.
2. Patrzysz na AO w ciszy. Ma być w środku skali i drżeć.
3. Podnosisz czułość, aż klaśnięcie wyraźnie wychyla odczyt, ale cisza nie siedzi na 0 albo 1023.

## Schemat podłączenia

![Uno: A0 do AO](../images/mic-sensitivity-wiring.svg)

AO na A0.

| Arduino Uno | Mikrofon z regulacją | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | masa |
| A0 | AO | sygnał |

Okablowanie i schemat ideowy: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).

## Przykładowy kod

Podgląd surowego sygnału, żeby ustawić pokrętło.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(10);
}
```

Linia przyklejona do 0 albo 1023 to za duże wzmocnienie. Linia martwa w środku to za małe albo zły pin. Szpilka przy klaśnięciu, w okolicy środka w ciszy, to dobre ustawienie.

## Ograniczenia i problemy

- Pokrętło na maksimum robi z czujnika generator śmieci.
- To nadal nie jest wejście liniowe do nagrywania.

## Zastosowania

- Klaśnięcie w cichym pokoju, po ustawieniu progu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).
