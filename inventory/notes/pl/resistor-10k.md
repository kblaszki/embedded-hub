# Rezystor 10 kΩ

## Podstawowe informacje

- Nazwa: rezystor 10 kΩ.
- Model: rezystor z zestawu.
- Typ: element pasywny.
- Zastosowanie: dół dzielnika przy fotorezystorze i termistorze, pull-up, gdy pin nie ma własnego.
- Zasada działania: z drugim elementem 10 kΩ daje pół napięcia w punkcie środkowym, gdy oba mają tyle samo omów. Przy termistorze 10 kΩ w 25 °C właśnie tak jest.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Rezystancja | 10 kΩ |
| Paski | brązowy, czarny, pomarańczowy, złoty |
| Rola | dzielnik albo pull-up. Za duży, żeby ograniczać diodę do przyzwoitej jasności |
| Polaryzacja | brak |

## Budowa i pinout

![Rezystor 10 kΩ](../images/resistor-10k-pinout.svg)

Dwie nóżki. W dzielniku jedna jest na węźle z A0, druga na masie, gdy stały rezystor jest na dole.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 1 | węzeł | A0 i drugi element |
| 2 | masa albo zasilanie | dół albo góra dzielnika |

## Zasada działania, krok po kroku

1. Dwa elementy w szeregu dzielą napięcie proporcjonalnie do rezystancji.
2. Węzeł idzie na A0, który prawie nie pobiera prądu.

## Wzory

Gdy dolny rezystor to 10 kΩ, a górny ma rezystancję R: `Vnode = 5.0 * 10000 / (R + 10000)`.

## Schemat podłączenia

![10 kΩ od A0 do GND](../images/resistor-10k-wiring.svg)

Przy LDR i NTC z tych notatek: 10 kΩ między A0 a GND.

| Arduino Uno | Rezystor 10 kΩ | Uwagi |
| --- | --- | --- |
| A0 | węzeł | środek dzielnika |
| GND | druga nóżka | dół |

Okablowanie i schemat ideowy: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).

## Przykładowy kod

Odczyt jest przy `photoresistor` i `thermistor-10k`.

Około 512 na A0 przy równych 10 kΩ znaczy, że dzielnik jest złożony. Skraj skali znaczy, że któraś nóżka siedzi na szynie zamiast na węźle.

## Ograniczenia i problemy

- 10 kΩ w szeregu z diodą daje ledwo widoczne światło.
- Jako pull-up jest w sam raz. Jako ogranicznik silnika jest bezużyteczny.

## Zastosowania

- Dzielnik LDR i NTC.
- Pull-up przycisku, gdy nie używasz `INPUT_PULLUP`.

## Źródła

- Lekcja w tym repozytorium: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).
