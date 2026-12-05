# Koszyk baterii

## Podstawowe informacje

- Nazwa: koszyk baterii z zestawu ESP32.
- Model: koszyk, którego liczba ogniw nie jest na sztywno wpisana w zestaw. Policz komory, zanim przyjmiesz napięcie.
- Typ: zasilanie.
- Zastosowanie: źródło do VIN albo do przetwornicy, po pomiarze.
- Zasada działania: ogniwa w szeregu. Napięcie to liczba ogniw razy około 1,5 V dla alkalicznych. Czerwony to plus. Do pinu 5 V ani do 3V3 tego nie podłączasz.
- Producent: część zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 1,5 V razy liczba komór, alkaliczne. Zmierz |
| Przewody | czerwony plus, czarny minus |
| Dokąd | VIN, gdy jest około 7–12 V. Przetwornica, gdy chcesz 5,00 V. Nie na 5 V i nie na 3V3 |

## Budowa i pinout

Dwa przewody. Komory w koszyku mają rysunek plusa i minusa.

## Zasada działania, krok po kroku

1. Liczysz komory i wkładasz ogniwa zgodnie z rysunkiem.
2. Mierzysz napięcie na pustych przewodach.
3. Wybierasz VIN albo przetwornicę według tej liczby.

## Schemat podłączenia

![Po pomiarze na VIN albo przetwornicę](../images/battery-holder-wiring.svg)

Po pomiarze. Wspólna masa z płytką, jeśli masy mają się spotkać.

| Koszyk | Koszyk baterii | Uwagi |
| --- | --- | --- |
| czerwony | VIN albo IN+ | po pomiarze |
| czarny | GND | wspólna masa |

Okablowanie i schemat ideowy: [lekcja 04](/pl/components/04-power-boards-and-buck/).

## Przykładowy kod

Brak kodu.

Miernik pokazuje około 1,5 V na komorę. Dużo mniej: jedno ogniwo odwrotnie albo pusta komora. Nie podłączaj, dopóki nie znasz tej liczby.

## Ograniczenia i problemy

- Zgadywanie napięcia po kolorze przewodu wkłada 9 V albo 6 V w zły pin.
- Zwarcie przewodów grzeje ogniwa.

## Zastosowania

- Zasilanie płytki albo przetwornicy poza USB.

## Źródła

- Lekcja w tym repozytorium: [lekcja 04](/pl/components/04-power-boards-and-buck/).
