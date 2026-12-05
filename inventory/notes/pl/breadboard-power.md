# Zasilacz płytki stykowej

## Podstawowe informacje

- Nazwa: zasilacz wpinany w płytkę stykową.
- Model: klasa MB102.
- Typ: zasilanie.
- Zastosowanie: osobne 5 V i 3,3 V na szynach, gdy pin 5 V Uno nie wyrabia.
- Zasada działania: moduł bierze napięcie z gniazda DC albo z USB i wystawia na szyny to, co wybierze zworka: 5 V, wyłączone albo 3,3 V. Nie stabilizuje „sam z siebie” na wartość z potencjometru. Tu potencjometru nie ma.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Wejście | około 6,5–12 V na gnieździe DC, albo USB |
| Wyjście | zworka 5 V, OFF albo 3,3 V, osobno na każdą szynę |
| Prąd | łącznie kilkaset mA. Nie jest to zasilacz silników 4WD |
| Polaryzacja | plus modułu na czerwoną linię płytki |

## Budowa i pinout

![MB102: zworki 5 V / OFF / 3,3 V](../images/breadboard-power-pinout.svg)

Dwa rzędy pinów wchodzą w szyny płytki. Zworka przy każdej szynie ma trzy pozycje. Napis + na module musi trafić w czerwoną kreskę. Odwrotnie włożony moduł podaje plus na niebieską szynę.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| DC | gniazdo beczkowe | wejście 6,5–12 V |
| USB | gniazdo USB, jeśli jest | drugie wejście |
| zworka | przy każdej szynie | 5 V, OFF, 3,3 V |
| + | szpilki przy czerwonej kresce | wyjście wybrane zworką |

## Zasada działania, krok po kroku

1. Wpinasz moduł tak, aby plus był na czerwonej szynie.
2. Zworkę ustawiasz na OFF, podajesz wejście i mierzysz szynę.
3. Dopiero potem przestawiasz zworkę na 5 V albo 3,3 V i podłączasz układ.

## Schemat podłączenia

![Wejście DC i szyny płytki](../images/breadboard-power-wiring.svg)

Masa szyny musi być wspólna z masą Uno, jeśli sygnał z szyny idzie do A0 albo do GPIO.

| Zasilanie | Zasilacz płytki stykowej | Uwagi |
| --- | --- | --- |
| gniazdo DC | wejście modułu | 6,5–12 V, plus w środku typowej wtyczki |
| szyna + | układ | po pomiarze |
| szyna − | GND Uno | wspólna masa |

Okablowanie i schemat ideowy: [lekcja 04](/pl/components/04-power-boards-and-buck/).

## Przykładowy kod

Moduł nie ma kodu. Jeśli Uno ma pilnować napięcia szyny, mierzysz je dzielnikiem, nie wprost, gdy szyna może być powyżej 5 V.

Multimetr na szynie pokazuje około 5,0 V albo 3,3 V zgodnie ze zworką. 0 V przy zapalonej diodzie modułu to zworka OFF albo plus na niebieskiej szynie.

## Ograniczenia i problemy

- Odwrotne wpięcie w płytkę zamienia szyny.
- Wejście powyżej około 12 V grzeje stabilizatory.
- Silniki TT z tego modułu resetują napięcie przy starcie.

## Zastosowania

- Szyna 3,3 V obok Uno, które samo ma słaby pin 3,3 V.
- Zasilanie części układu z USB modułu, a logiki z Uno, przy wspólnej masie.

## Źródła

- Lekcja w tym repozytorium: [lekcja 04](/pl/components/04-power-boards-and-buck/).
