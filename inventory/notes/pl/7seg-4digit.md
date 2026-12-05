# Wyświetlacz 7-segmentowy, 4 cyfry

## Podstawowe informacje

- Nazwa: czterocyfrowy wyświetlacz 7-segmentowy.
- Model: albo goła kostka 12-pinowa do multipleksowania, albo moduł z TM1637 i czterema pinami. Liczysz piny, zanim wybierzesz szkic.
- Typ: wyświetlacz.
- Zastosowanie: zegar, licznik, napięcie w czterech cyfrach.
- Zasada działania: cztery cyfry dzielą te same kreski. Albo włączasz jedną cyfrę na około 2 ms i przełączasz je szybciej, niż oko nadąża, albo TM1637 robi to sam, a ty wysyłasz dwie linie.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Wariant 12 pinów | 8 segmentów plus 4 wybory cyfr. Rezystor 220 Ω na każdą kreskę |
| Wariant TM1637 | 4 piny: VCC, GND, CLK, DIO. Rezystory są na module |
| Napięcie | 5 V |
| Multipleks | około 2 ms na cyfrę, inaczej obraz mryga |

## Budowa i pinout

![Kostka 12-pinowa, przód, kropka z prawej](../images/7seg-4digit-pinout.svg)

To jest goła kostka z katalogu: cztery cyfry, po sześć pinów u góry i u dołu. Patrzysz na przód. Górny rząd od lewej: 12 DIG1, 11 a, 10 f, 9 DIG2, 8 DIG3, 7 b. Dolny rząd od lewej: 1 e, 2 d, 3 DP, 4 c, 5 g, 6 DIG4. Moduł TM1637 ma inne, cztery piny w jednym rzędzie i nie używa tego rysunku.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 12 DIG1 | góra, skrajny lewy | wybór pierwszej cyfry |
| 11 a | góra | segment a, przez 220 Ω |
| 10 f | góra | segment f, przez 220 Ω |
| 9 DIG2 | góra | wybór drugiej cyfry |
| 8 DIG3 | góra | wybór trzeciej cyfry |
| 7 b | góra, skrajny prawy | segment b, przez 220 Ω |
| 1 e | dół, skrajny lewy | segment e, przez 220 Ω |
| 2 d | dół | segment d, przez 220 Ω |
| 3 DP | dół | kropka, przez 220 Ω |
| 4 c | dół | segment c, przez 220 Ω |
| 5 g | dół | segment g, przez 220 Ω |
| 6 DIG4 | dół, skrajny prawy | wybór czwartej cyfry |

## Zasada działania, krok po kroku

1. Liczysz piny.
2. Przy czterech pinach wysyłasz cyfry do TM1637. Układ sam multipleksuje.
3. Przy dwunastu pinach trzymasz włączoną tylko jedną cyfrę naraz i zmieniasz ją co około 2 ms.

## Schemat podłączenia

![12 osobnych przewodów: segmenty przez 220 Ω, cyfry na D10–D13](../images/7seg-4digit-wiring.svg)

Każdy segment ma własny 220 Ω. Każda cyfra ma własny pin wyboru. Przy wspólnej katodzie cyfrę włącza LOW na jej DIG.

| Arduino Uno | Wyświetlacz 7-segmentowy, 4 cyfry | Uwagi |
| --- | --- | --- |
| D2 | 11 a | 220 Ω |
| D3 | 7 b | 220 Ω |
| D4 | 4 c | 220 Ω |
| D5 | 2 d | 220 Ω |
| D6 | 1 e | 220 Ω |
| D7 | 10 f | 220 Ω |
| D8 | 5 g | 220 Ω |
| D9 | 3 DP | 220 Ω |
| D10 | 12 DIG1 | wybór cyfry |
| D11 | 9 DIG2 | wybór cyfry |
| D12 | 8 DIG3 | wybór cyfry |
| D13 | 6 DIG4 | wybór cyfry |

Okablowanie i schemat ideowy: [lekcja 18](/pl/components/18-seven-segment-displays/).

## Przykładowy kod

Rysunek powyżej to goła kostka 12-pinowa. Szkic niżej jest dla innego elementu: modułu TM1637 z czterema pinami CLK i DIO. Tych dwóch rzeczy nie mieszaj.

Dla modułu czteropinowego: biblioteka TM1637Display. Dla gołej kostki z rysunku włączasz jedną cyfrę naraz i nie używasz długiego `delay`.

```cpp
#include <TM1637Display.h>

TM1637Display disp(2, 3);

void setup() {
  disp.setBrightness(2);
  disp.showNumberDec(1234);
}

void loop() {}
```

Liczba 1234 znaczy, że to TM1637 i piny CLK/DIO są dobre. Nic nie świeci na gołej kostce 12-pinowej, bo ten szkic nie jest dla niej. Jasność 7 bywa ostra. Zostaw 2.

## Ograniczenia i problemy

- Długi `delay` przy multipleksie gołej kostki gasi trzy cyfry albo mryga.
- TM1637 i goła kostka nie dzielą kodu.
- Dwukropek na module zegarowym jest osobnym segmentem i nie każda biblioteka go rusza.

## Zastosowania

- Zegar HH:MM.
- Licznik czterocyfrowy.

## Źródła

- Lekcja w tym repozytorium: [lekcja 18](/pl/components/18-seven-segment-displays/).
