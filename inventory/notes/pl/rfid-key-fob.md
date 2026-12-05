# Brelok RFID

## Podstawowe informacje

- Nazwa: brelok zbliżeniowy.
- Model: tag 13,56 MHz w okrągłej obudowie, ten sam rodzaj układu co karta.
- Typ: tag, bez pinów.
- Zastosowanie: drugi klucz, wygodniejszy niż karta.
- Zasada działania: jak karta. Pole czytnika zasila układ, układ odsyła swój UID. Numer jest inny niż na karcie z tego samego zestawu.
- Producent: brelok z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Częstotliwość | 13,56 MHz |
| Zasilanie | z pola, brak baterii |
| UID | własny, inny niż `rfid-card` |
| Interfejs | brak pinów |

## Budowa i pinout

Brak pinów. Przykładasz płaską stronę do anteny RC522.

## Zasada działania, krok po kroku

1. Brelok wchodzi w pole.
2. Odsyła swój UID.
3. Porównujesz go osobno od karty, jeśli oba mają otwierać zamek.

## Schemat podłączenia

Okablowanie jest wyłącznie przy czytniku.

Okablowanie i schemat ideowy: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).

## Przykładowy kod

Ten sam czytnik co przy karcie. W zamku trzymasz listę UID, nie jeden numer.

UID breloka jest stały i różny od karty. Jeśli oba dają ten sam numer, czytasz dwa razy ten sam przedmiot.

## Ograniczenia i problemy

- Metalowy brelok obok skraca zasięg.
- Pęknięta obudowa nie psuje układu, dopóki antena w środku jest cała.

## Zastosowania

- Drugi klucz do tego samego czytnika.

## Źródła

- Lekcja w tym repozytorium: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).
