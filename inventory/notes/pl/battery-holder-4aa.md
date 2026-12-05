# Koszyk 4×AA

## Podstawowe informacje

- Nazwa: koszyk na cztery paluszki.
- Model: koszyk z zestawu 4WD, dwa przewody.
- Typ: zasilanie.
- Zastosowanie: zasilanie silników przez L298N.
- Zasada działania: cztery ogniwa w szeregu. Alkaliczne dają około 6 V, NiMH około 4,8 V. To za mało na VIN Uno, bo stabilizator potrzebuje około 7 V. Na zacisk silnikowy L298N jest w sam raz.
- Producent: część zestawu 4WD.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | około 6 V alkaliczne, około 4,8 V NiMH |
| Prąd | wystarcza na TT przez krótki czas. Ogniwa się grzeją przy długim zwarciu |
| Dokąd | zacisk silników L298N, nie VIN |

## Budowa i pinout

![Koszyk 4×AA](../images/battery-holder-4aa-pinout.svg)

Czerwony plus, czarny minus. Ogniwa wkładasz zgodnie z rysunkiem w koszyku. Jedno odwrócone odejmuje napięcie zamiast dodawać.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| + | czerwony | plus szeregu |
| − | czarny | minus, wspólna masa z Uno |

## Zasada działania, krok po kroku

1. Cztery ogniwa zgodnie ze strzałkami.
2. Czerwony na zacisk +12 V mostka, mimo napisu 12 V.
3. Czarny na GND mostka i na GND Uno.

## Schemat podłączenia

![Koszyk na zacisk silników](../images/battery-holder-4aa-wiring.svg)

Wspólna masa jest obowiązkowa. Bez niej kierunki silników są losowe.

| 4×AA | L298N | Uwagi |
| --- | --- | --- |
| czerwony | L298N +12V | zasilanie silników |
| czarny | GND | mostek i Uno |

Okablowanie i schemat ideowy: [lekcja 04](/pl/components/04-power-boards-and-buck/), [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).

## Przykładowy kod

Kod jest przy mostku, nie przy koszyku.

Miernik na pustym koszyku pokazuje około 6 V. Uno z tego napięcia na VIN restartuje się w kółko. Silniki jadą, gdy mostek ma tę szynę i wspólną masę.

## Ograniczenia i problemy

- Na VIN jest za niskie.
- Zwarte przewody grzeją ogniwa.
- Jedno ogniwo odwrotnie daje około 3 V albo mniej i silniki ledwo żyją.

## Zastosowania

- Zasilanie `l298n-motor-driver` w robocie 4WD.

## Źródła

- Lekcja w tym repozytorium: [lekcja 04](/pl/components/04-power-boards-and-buck/).
- Lekcja w tym repozytorium: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).
