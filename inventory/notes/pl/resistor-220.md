# Rezystor 220 Ω

## Podstawowe informacje

- Nazwa: rezystor 220 Ω.
- Model: rezystor z zestawu, zwykle 0,25 W.
- Typ: element pasywny.
- Zastosowanie: ograniczenie prądu diody przy 5 V.
- Zasada działania: prąd przez niego to napięcie na nim podzielone przez 220 Ω. Przy diodzie bierze na siebie różnicę między 5 V a Vf.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Rezystancja | 220 Ω |
| Paski | czerwony, czerwony, brązowy, złoty przy 5 % |
| Moc | zwykle 0,25 W. Przy 5 V i samej rezystancji wyszłoby za dużo, ale z diodą jest około 0,05 W |
| Polaryzacja | brak |

## Budowa i pinout

![Rezystor 220 Ω](../images/resistor-220-pinout.svg)

Dwie nóżki, dowolny kierunek. Kolor pasków czytasz od tego końca, który jest bliżej krawędzi, złoty pasek zwykle na końcu.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 1 | jedna nóżka | do GPIO albo 5 V |
| 2 | druga nóżka | do anody diody |

## Zasada działania, krok po kroku

1. Napięcie na rezystorze to 5 V minus Vf diody.
2. Prąd jest ten sam w rezystorze i w diodzie, bo są w szeregu.

## Wzory

`I = (Vcc - Vf) / 220`. Dla czerwonej diody i 2 V: `(5 - 2) / 220 ≈ 14 mA`.

## Schemat podłączenia

![220 Ω w szeregu z diodą](../images/resistor-220-wiring.svg)

W szeregu z diodą. Sam rezystor między 5 V a masą grzeje się mocniej, niż w roli ogranicznika diody, i nie jest to jego robota w tych zestawach.

| Arduino Uno | Rezystor 220 Ω | Uwagi |
| --- | --- | --- |
| D8 | nóżka 1 | źródło |
| anoda LED | nóżka 2 | szereg |

Okablowanie i schemat ideowy: [lekcja 01](/pl/components/01-breadboard-led-resistor/).

## Przykładowy kod

Rezystor nie ma kodu. Szkic jest przy diodzie.

Dioda o normalnej jasności znaczy, że 220 Ω jest w szeregu. Dioda oślepiająca i ciepła to zwarcie obok rezystora albo rezystor o dużo mniejszej wartości.

## Ograniczenia i problemy

- Pomyłka z 220 kΩ daje diodę, która prawie nie świeci. Złoty pasek i brak dwóch zer na końcu odróżnia 220 Ω od 220 kΩ.
- Nie jest bezpiecznikiem.

## Zastosowania

- Każda dioda 5 mm w tym zestawie przy 5 V.

## Źródła

- Lekcja w tym repozytorium: [lekcja 01](/pl/components/01-breadboard-led-resistor/).
