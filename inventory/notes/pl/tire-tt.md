# Opona TT

## Podstawowe informacje

- Nazwa: opona na silnik TT.
- Model: plastikowa opona o średnicy około 65 mm, wciskana na wał przekładni.
- Typ: część mechaniczna.
- Zastosowanie: koło robota 4WD.
- Zasada działania: nie ma elektryczności. Tarcie o podłogę zamienia obrót wału na jazdę. Średnica wchodzi do przeliczenia drogi.
- Producent: część zestawu 4WD.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Średnica | około 65 mm |
| Obwód | około 20,4 cm. Zmierz swoją, bo bieżnik się różni |
| Montaż | wcisk na wał `gear-motor-tt` |
| Interfejs | brak |

## Budowa i pinout

Brak pinów. Otwór w piaście pasuje na spłaszczony wał żółtej przekładni. Dociśnij do końca, inaczej opona zsuwa się przy pierwszym zakręcie.

## Zasada działania, krok po kroku

1. Wał wchodzi w piastę.
2. Obrót wału obraca oponę.
3. Droga na jeden obrót to obwód, czyli średnica razy pi.

## Wzory

`dystans_cm = obroty * srednica_cm * 3.1416`

Przy 6,5 cm jeden obrót to około 20,4 cm. Poślizg na gładkiej podłodze skraca rzeczywistą drogę.

## Schemat podłączenia

Nie podłączasz jej do płytki. Siedzi na `gear-motor-tt`.

Okablowanie i schemat ideowy: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).

## Przykładowy kod

Brak kodu opony. Drogę liczysz z obrotów silnika, jeśli masz tarczę i czujnik szczelinowy.

Opona, która ociera o ramę, hamuje silnik i grzeje mostek. Po montażu zakręć kołem palcem. Ma iść lekko.

## Ograniczenia i problemy

- Gładka podłoga i twardy plastik ślizgają się. Liczona droga jest za długa.
- Opona niedopchnięta spada z wału.

## Zastosowania

- Cztery koła zestawu 4WD.

## Źródła

- Lekcja w tym repozytorium: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).
