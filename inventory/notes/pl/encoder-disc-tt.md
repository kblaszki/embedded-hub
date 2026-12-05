# Tarcza enkodera TT

## Podstawowe informacje

- Nazwa: tarcza z otworami na wał silnika TT.
- Model: plastikowa tarcza z zestawu 4WD, bez elektroniki.
- Typ: część mechaniczna.
- Zastosowanie: zliczanie obrotów koła razem z `optical-break`.
- Zasada działania: sama tarcza nic nie mierzy. Otwory przerywają wiązkę czujnika szczelinowego. Liczba zboczy na obrót to liczba szczelin.
- Producent: część zestawu 4WD.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Interfejs | brak. Czyta ją `optical-break` |
| Montaż | na wale `gear-motor-tt`, tak aby zęby wchodziły w szczelinę |
| Rozdzielczość | tyle impulsów na obrót, ile szczelin. Policz je raz |

## Budowa i pinout

Brak pinów. Otwór środkowy na wał. Czujnik szczelinowy ustawiasz tak, że materiał tarczy wchodzi między diody, a nie mija je z boku.

## Zasada działania, krok po kroku

1. Tarcza kręci się z wałem.
2. Każda szczelina przerywa wiązkę.
3. Przerwanie na D2 zwiększa licznik.

## Wzory

`obroty = impulsy / liczba_szczelin`

Drogę liczysz dalej z obwodu `tire-tt`.

## Schemat podłączenia

Tarczy nie podłączasz. Podłączasz `optical-break`, jak w jego nocie, i ustawiasz go na tej tarczy.

Okablowanie i schemat ideowy: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).

## Przykładowy kod

Kod jest przy `optical-break`. Tu przypomnienie: licz zbocza, a szczeliny policz ręcznie.

Licznik, który stoi przy kręcącym się kole, znaczy, że tarcza mija czujnik bokiem. Licznik, który rośnie dwa razy za szybko, łapie oba zbocza albo drgania.

## Ograniczenia i problemy

- Tarcza bez czujnika nie daje prędkości.
- Krzywa tarcza ociera o obudowę czujnika i hamuje koło.

## Zastosowania

- Pomiar drogi robota.
- Wyrównanie obrotów lewego i prawego koła.

## Źródła

- Lekcja w tym repozytorium: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).
