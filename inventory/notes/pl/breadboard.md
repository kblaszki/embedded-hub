# Płytka stykowa

## Podstawowe informacje

- Nazwa: płytka stykowa bez lutowania.
- Model: płytka z zestawu, z rowkiem pośrodku.
- Typ: połączenia.
- Zastosowanie: składanie układów z tych notatek bez lutownicy.
- Zasada działania: pięć otworów w rzędzie jest ze sobą zwarte. Rów pośrodku rozcina rząd, dlatego układ scalony siada nogami po dwóch stronach. Szyny po bokach, czerwona i niebieska, biegną wzdłuż i nie są połączone z rzędami, dopóki sam ich nie zewrzesz.
- Producent: płytka z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Rząd | 5 otworów, jeden węzeł |
| Rów | rozcina rząd na dwie piątki |
| Szyny | czerwona i niebieska wzdłuż krawędzi. Czasem przerwane w połowie długości |
| Prąd | styki nie są do silnika TT. Do sygnałów i diod tak |

## Budowa i pinout

![Płytka stykowa: rzędy i szyny](../images/breadboard-pinout.svg)

Otwór nie ma nazwy pinu. Liczy się rząd. Dwie nóżki w jednym rzędzie pięciu otworów są zwarte. Dwie nóżki po dwóch stronach rowka nie są.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| rząd | pięć otworów | jeden węzeł |
| rów | środek | przerwa pod układ scalony |
| czerwona | krawędź | szyna, którą sam łączysz z 5 V |
| niebieska | krawędź | szyna masy |

## Zasada działania, krok po kroku

1. Łączysz czerwoną szynę z 5 V i niebieską z GND.
2. Nóżki elementu wstawiasz w jeden rząd, jeśli mają być zwarte, albo w sąsiednie rzędy, jeśli mają iść dalej przewodem.
3. Układ scalony siada na rowku.

## Schemat podłączenia

![5 V i GND na szyny](../images/breadboard-wiring.svg)

Z Uno: 5 V na czerwoną, GND na niebieską. Reszta układu korzysta z tych szyn.

| Arduino Uno | Płytka stykowa | Uwagi |
| --- | --- | --- |
| 5V | czerwona szyna | plus |
| GND | niebieska szyna | masa |

Okablowanie i schemat ideowy: [lekcja 01](/pl/components/01-breadboard-led-resistor/).

## Przykładowy kod

Brak kodu.

Dioda z rezystorem między czerwoną szyną a niebieską świeci, gdy szyny dostały zasilanie. Nie świeci, a na pinie 5 V jest napięcie: szyna jest przerwana w połowie albo przewód siedzi w innym rzędzie niż nóżka.

## Ograniczenia i problemy

- Zużyte styki trzymają nóżkę słabo i układ działa do poruszenia stołu.
- Gruby pin złącza laboratoryjnego rozpycha styk.
- Szyna przerwana w środku wygląda jak jeden przewód, a nim nie jest.

## Zastosowania

- Każdy układ z tych notatek przed lutowaniem.

## Źródła

- Lekcja w tym repozytorium: [lekcja 01](/pl/components/01-breadboard-led-resistor/).
