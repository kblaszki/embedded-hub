# Rezystor 1 kΩ

## Podstawowe informacje

- Nazwa: rezystor 1 kΩ.
- Model: rezystor z zestawu.
- Typ: element pasywny.
- Zastosowanie: prąd bazy tranzystora S8050 albo S8550.
- Zasada działania: ogranicza prąd między GPIO a bazą. Przy 5 V i spadku złącza baza-emiter około 0,7 V zostaje około 4,3 mA.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Rezystancja | 1 kΩ |
| Paski | brązowy, czarny, czerwony, złoty |
| Prąd bazy z 5 V | około 4,3 mA |
| Polaryzacja | brak |

## Budowa i pinout

![Rezystor 1 kΩ](../images/resistor-1k-pinout.svg)

Dwie nóżki. W obwodzie bazy jedna idzie do GPIO, druga do bazy. Kierunek rezystora jest obojętny.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 1 | od GPIO | D5 w lekcji silnika |
| 2 | do bazy | środkowa nóżka TO-92 |

## Zasada działania, krok po kroku

1. HIGH na GPIO podaje prąd przez 1 kΩ do bazy.
2. Tranzystor przewodzi w kolektorze wielokrotnie większy prąd.

## Wzory

`Ib ≈ (5.0 - 0.7) / 1000 = 4.3 mA`. To wystarcza, żeby S8050 włączył mały silnik, i jest bezpieczne dla pinu.

## Schemat podłączenia

![1 kΩ między D5 a bazą](../images/resistor-1k-wiring.svg)

Między D5 a bazą. Nie zamiast tranzystora.

| Arduino Uno | Rezystor 1 kΩ | Uwagi |
| --- | --- | --- |
| D5 | nóżka od GPIO | sygnał |
| baza | druga nóżka | S8050 albo S8550 |

Okablowanie i schemat ideowy: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).

## Przykładowy kod

Kod jest przy `transistor-s8050` i `dc-motor-130`.

Silnik rusza, a pin nie jest gorący. Silnik stoi, a baza ma 0,7 V względem emitera: rezystor jest, tranzystor nie przewodzi z innego powodu. Baza na 5 V bez spadku: rezystora nie ma w szeregu.

## Ograniczenia i problemy

- 1 Ω zamiast 1 kΩ, przez złą kropkę na paskach, przeciąża pin.
- Do diody 1 kΩ daje blady punkt. Do diody zostaw 220 Ω.

## Zastosowania

- Rezystor bazy przy S8050 i S8550.

## Źródła

- Lekcja w tym repozytorium: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).
