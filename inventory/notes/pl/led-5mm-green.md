# LED 5 mm, zielona

## Podstawowe informacje

- Nazwa: dioda świecąca 5 mm, zielona.
- Model: dioda z zestawu, bez oznaczenia producenta na soczewce.
- Typ: dioda.
- Zastosowanie: kontrolka zielona.
- Zasada działania: prąd płynie tylko od anody do katody i wtedy złącze świeci. Odwrotnie włożona dioda milczy. Bez rezystora szeregowego prąd ogranicza tylko pin albo sama dioda, i jedno z nich pada.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie przewodzenia | około 2,0–3,2 V. Czysta zieleń jest bliżej 3 V |
| Rezystor przy 5 V | 220 Ω |
| Prąd przy 5 V i 220 Ω | około 8–14 mA |
| Prąd pinu Uno | zostaw zapas poniżej 20 mA. Jedna dioda na pin |
| Polaryzacja | dłuższa nóżka to anoda. Od wewnątrz większy kielich to katoda |

## Budowa i pinout

![LED zielona: anoda i katoda](../images/led-5mm-green-pinout.svg)

Dwie nóżki. Dłuższa to plus. Przycięta na wymiar traci tę wskazówkę: wtedy patrzysz pod soczewkę. Większa miseczka to katoda.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| A | dłuższa nóżka | anoda, od strony rezystora |
| K | krótsza nóżka | katoda do GND |

Zielona z wysokim Vf na 3,3 V i 220 Ω bywa blada. Przy 5 V 220 Ω jest w sam raz.

## Zasada działania, krok po kroku

1. GPIO albo szyna 5 V podaje napięcie przez rezystor na anodę.
2. Prąd wraca katodą do masy.
3. HIGH na pinie zapala diodę, LOW gasi.

## Wzory

`I = (5.0 - Vf) / 220`

Przy Vf z tabeli wychodzi prąd podany obok. Na 3,3 V ten sam rezystor daje mniej prądu, a dioda o wysokim Vf bywa ledwo widoczna.

## Schemat podłączenia

![Uno: D8 przez 220 Ω](../images/led-5mm-green-wiring.svg)

D8, rezystor 220 Ω, anoda, katoda, GND. Kolejność rezystora i diody w szeregu może być odwrotna.

| Arduino Uno | LED 5 mm, zielona | Uwagi |
| --- | --- | --- |
| D8 | anoda | przez 220 Ω |
| GND | katoda | krótsza nóżka |

Okablowanie i schemat ideowy: [lekcja 01](/pl/components/01-breadboard-led-resistor/).

## Przykładowy kod

Zwykłe wyjście. Biblioteka nie jest potrzebna.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(300);
  digitalWrite(8, LOW);
  delay(300);
}
```

Dioda mruga. Ciemno przy ciepłym pinie: odwrotna polaryzacja albo brak rezystora i dioda już nie żyje. Słabe światło na ESP32 przy 3,3 V jest zgodne z Vf, nie z złym szkicem.

## Ograniczenia i problemy

- Bez rezystora pin albo dioda dostaje za duży prąd.
- Kilka diod równolegle na jednym pinie dzieli prąd nierówno.
- PWM ściemnia średnim prądem. Pin musi mieć tyldę, na Uno na przykład D9.

## Zastosowania

- Kontrolka stanu.
- Sygnał, że szkic żyje.

## Źródła

- Lekcja w tym repozytorium: [lekcja 01](/pl/components/01-breadboard-led-resistor/).
