# Przetwornica MP1584

## Podstawowe informacje

- Nazwa: przetwornica obniżająca.
- Model: moduł na układzie MP1584EN.
- Typ: zasilanie.
- Zastosowanie: z 9–12 V zrobić 5,00 V albo 3,30 V dla układu, z mniejszym grzaniem niż stabilizator liniowy.
- Zasada działania: układ kluczuje cewkę i uśrednia napięcie. Potencjometr na płytce ustawia wyjście. Z fabryki jest w przypadkowym położeniu. Mierzysz wyjście, zanim cokolwiek do niego podepniesz.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Wejście | typowo 4,5–28 V |
| Wyjście | regulowane, mniej więcej 0,8–20 V, zawsze poniżej wejścia |
| Prąd | około 1–2 A ciągle, zależnie od egzemplarza i chłodzenia. Nie wierz naklejce 3 A bez pomiaru temperatury |
| Potencjometr | wieloobrotowy. Jeden obrót to duża zmiana napięcia |

## Budowa i pinout

![MP1584: IN+, IN−, OUT+, OUT−](../images/buck-mp1584-pinout.svg)

Cztery pola: IN+, IN−, OUT+, OUT−. Potencjometr jest mały, przy cewce. Plusa baterii nie kładziesz na OUT.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| IN+ | napis IN+ | plus źródła |
| IN− | napis IN− | minus źródła |
| OUT+ | napis OUT+ | plus po regulacji |
| OUT− | napis OUT− | masa wyjścia, wspólna ze źródłem |

## Zasada działania, krok po kroku

1. Podłączasz tylko wejście.
2. Mierzysz OUT+ względem OUT−.
3. Kręcisz potencjometr, aż miernik pokaże 5,00 V albo 3,30 V.
4. Dopiero wtedy podłączasz obciążenie.

## Schemat podłączenia

![Bateria na wejście, szyna na wyjście](../images/buck-mp1584-wiring.svg)

Bateria 9 V na IN. Wyjście na szynę. Masa wyjścia wspólna z Uno, jeśli sygnały idą między nimi.

| Bateria | Przetwornica MP1584 | Uwagi |
| --- | --- | --- |
| bateria + | IN+ | źródło |
| bateria − | IN− | źródło |
| szyna + | OUT+ | po ustawieniu 5,00 V |
| GND Uno | OUT− | wspólna masa |

Okablowanie i schemat ideowy: [lekcja 04](/pl/components/04-power-boards-and-buck/).

## Przykładowy kod

Brak kodu. Napięcie sprawdzasz multimetrem, nie szkicem, zanim podepniesz układ.

5,00 V na mierniku przy kręceniu potencjometru znaczy, że wejście żyje. Napięcie, które skacze o kilka woltów na jeden obrót, to normalne przy wieloobrotowym pokrętle blisko skraju. Zatrzymaj się na wartości, której układ naprawdę potrzebuje.

## Ograniczenia i problemy

- Podłączenie układu przed pomiarem potrafi podać 12 V na moduł 5 V.
- Zwarcie wyjścia grzeje układ. Nie każdy egzemplarz ma skuteczne ograniczenie.
- Wyjście jest zaszumione od kluczowania. Do ADC dokładaj kondensator przy wejściu analogowym.

## Zastosowania

- 5 V z baterii 9 V albo z 12 V, bez grzania stabilizatora Uno.

## Źródła

- Lekcja w tym repozytorium: [lekcja 04](/pl/components/04-power-boards-and-buck/).
