# Złącze baterii 9 V

## Podstawowe informacje

- Nazwa: zatrzask na baterię 9 V.
- Model: dwa oczka, czerwony plus, czarny minus.
- Typ: zasilanie.
- Zastosowanie: zasilenie VIN na Uno albo wejścia przetwornicy.
- Zasada działania: tylko łączy bieguny baterii z przewodami. Bateria 9 V ma dużą rezystancję wewnętrzną. Na VIN Uno, przy małym poborze, pasuje. Do silnika TT siada.
- Producent: część zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | około 9 V ze świeżej baterii, spada pod obciążeniem |
| Plus | czerwony przewód |
| Dokąd | VIN albo IN+ przetwornicy. Nie na pin 5 V |

## Budowa i pinout

![Zatrzask 9 V: czerwony i czarny](../images/battery-snap-9v-pinout.svg)

Większe oczko baterii to plus i wchodzi w mniejsze kółko zatrzasku, które jest na czerwonym przewodzie. Odwrotnie włożona wtyczka nie siada do końca.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| + | czerwony | plus baterii |
| − | czarny | minus |

## Zasada działania, krok po kroku

1. Zatrzask siada na baterii.
2. Czerwony idzie na VIN albo na IN+ przetwornicy.
3. Czarny na GND, wspólny z resztą układu.

## Schemat podłączenia

![Czerwony na VIN](../images/battery-snap-9v-wiring.svg)

Nie wtykaj czerwonego w pin 5 V. To pin wyjściowy.

| 9 V | Uno VIN | Uwagi |
| --- | --- | --- |
| czerwony | VIN | albo IN+ przetwornicy |
| czarny | GND | wspólna masa |

Okablowanie i schemat ideowy: [lekcja 04](/pl/components/04-power-boards-and-buck/).

## Przykładowy kod

Brak kodu.

Uno wstaje z baterii po odłączeniu USB, a pin 5 V ma około 5 V. Pin 5 V ma 9 V: czerwony siedzi na złym pinie, odłącz go. Silnik nie rusza, a napięcie baterii siada poniżej 7 V: ta bateria nie jest do silnika.

## Ograniczenia i problemy

- Pin 5 V nie jest wejściem.
- Duży prąd silnika zapada napięcie i resetuje płytkę.
- Odwrotna polaryzacja na VIN potrafi spalić ścieżkę, jeśli klon nie ma diody.

## Zastosowania

- Uno bez USB, przy czujnikach.
- Wejście `buck-mp1584`.

## Źródła

- Lekcja w tym repozytorium: [lekcja 04](/pl/components/04-power-boards-and-buck/).
