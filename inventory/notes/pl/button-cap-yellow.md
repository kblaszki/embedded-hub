# Nasadka przycisku

## Podstawowe informacje

- Nazwa: żółta nasadka na przycisk.
- Model: plastikowy klocek z zestawu ESP32, na `pushbutton-tactile`.
- Typ: część mechaniczna.
- Zastosowanie: większe pole nacisku i kolor, po którym poznajesz przycisk.
- Zasada działania: nie ma styków. Siada na tłoczku przycisku taktowego. Obwód się nie zmienia.
- Producent: część zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Interfejs | brak |
| Montaż | wcisk na tłoczek `pushbutton-tactile` |
| Elektryka | brak |

## Budowa i pinout

Brak pinów. Otwór od spodu pasuje na kwadratowy tłoczek.

## Zasada działania, krok po kroku

1. Wciskasz nasadkę na przycisk.
2. Naciśnięcie nasadki naciska tłoczek.

## Schemat podłączenia

Okablowanie zostaje przy `pushbutton-tactile`.

Okablowanie i schemat ideowy: [lekcja 03](/pl/components/03-button-input-pullup/).

## Przykładowy kod

Brak kodu.

Klik pod palcem jest głębszy. Jeśli nasadka spada, tłoczek jest za mały albo nasadka jest od innego przycisku.

## Ograniczenia i problemy

- Nie zamienia przycisku w inny sygnał.
- Krzywa nasadka klinuje tłoczek.

## Zastosowania

- Oznaczenie kolorem kilku przycisków na płytce.

## Źródła

- Lekcja w tym repozytorium: [lekcja 03](/pl/components/03-button-input-pullup/).
