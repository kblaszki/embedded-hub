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

![TM1637: VCC, GND, CLK, DIO](../images/7seg-4digit-pinout.svg)

Moduł TM1637 ma cztery piny w rzędzie, podpisane. Goła kostka ma po sześć pinów z góry i z dołu: segmenty i DIG1–DIG4. Nie mieszaj tych dwóch szkiców.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | moduł 4-pinowy | 5 V |
| GND | moduł 4-pinowy | masa |
| CLK | moduł TM1637 | zegar |
| DIO | moduł TM1637 | dane |

Goła kostka 12-pinowa nie ma pinów CLK i DIO. Wtedy segmenty idą przez rezystory, a cyfry włączasz po kolei z D10–D13.

## Zasada działania, krok po kroku

1. Liczysz piny.
2. Przy czterech pinach wysyłasz cyfry do TM1637. Układ sam multipleksuje.
3. Przy dwunastu pinach trzymasz włączoną tylko jedną cyfrę naraz i zmieniasz ją co około 2 ms.

## Schemat podłączenia

![Uno: D2 do CLK, D3 do DIO](../images/7seg-4digit-wiring.svg)

Poniżej jest wariant TM1637, bo tak wygląda większość modułów z czterema przewodami. Gołą kostkę podłączasz jak jednocyfrową, plus cztery piny wyboru cyfry.

| Arduino Uno | Wyświetlacz 7-segmentowy, 4 cyfry | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie modułu |
| GND | GND | masa |
| D2 | CLK | zegar TM1637 |
| D3 | DIO | dane TM1637 |

Okablowanie i schemat ideowy: [lekcja 18](/pl/components/18-seven-segment-displays/).

## Przykładowy kod

Dla modułu czteropinowego: biblioteka TM1637Display. Dla gołej kostki: biblioteka SevSeg albo własne przełączanie cyfr w `loop` bez długiego `delay`.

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
