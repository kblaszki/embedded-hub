# Dioda samomigająca

## Podstawowe informacje

- Nazwa: moduł diody, która miga sama.
- Model: płytka z zestawu 45 czujników, generator na laminacie.
- Typ: wyjście.
- Zastosowanie: kontrolka, która mruga bez `delay` w szkicu.
- Zasada działania: układ na płytce sam przełącza diodę. Zasilanie wystarcza. Pin sygnału, jeśli jest, tylko zezwala na miganie albo je zatrzymuje. Nie ustawisz tu okresu z `delay`.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| Okres | ustalony na płytce, zwykle poniżej sekundy |
| Interfejs | zasilanie. S opcjonalnie |

## Budowa i pinout

![Dioda samomigająca: plus i minus](../images/led-blink-auto-pinout.svg)

Dwa albo trzy piny. Przy dwóch są tylko plus i minus. Przy trzech dochodzi S. Dioda mruga, gdy jest zasilanie i S nie jest świadomie wyłączone.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| + | napis + albo VCC | 5 V |
| − | napis − albo GND | masa |
| S | jeśli jest | zezwolenie |

## Zasada działania, krok po kroku

1. Podajesz 5 V i masę.
2. Generator na płytce włącza i wyłącza diodę.
3. S, jeśli jest, puszczone albo HIGH zwykle pozwala migać.

## Schemat podłączenia

![5 V i masa](../images/led-blink-auto-wiring.svg)

Do samej próby wystarczy 5 V i GND. S podłączasz, gdy chcesz móc zgasić miganie z pinu.

| Arduino Uno | Dioda samomigająca | Uwagi |
| --- | --- | --- |
| 5V | + | zasilanie |
| GND | − | masa |

Okablowanie i schemat ideowy: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).

## Przykładowy kod

Bez kodu dioda już mruga. Szkic jest potrzebny dopiero, gdy pin S ma ją gasić.

Miganie od samego zasilania potwierdza moduł. Stałe światło albo ciemność przy dobrym 5 V znaczy, że to zwykła dioda, nie ten moduł, albo S jest ściągnięte do masy.

## Ograniczenia i problemy

- Okresu nie zmienisz w kodzie.
- Jasność jest stała.

## Zastosowania

- Kontrolka „układ ma zasilanie”, bez zajmowania GPIO.

## Źródła

- Lekcja w tym repozytorium: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).
