# Potencjometr

## Podstawowe informacje

- Nazwa: potencjometr obrotowy.
- Model: zwykle 10 kΩ w zestawie, trzy nóżki.
- Typ: wejście analogowe.
- Zastosowanie: pokrętło o ograniczonym kącie, próg, jasność.
- Zasada działania: ścieżka rezystancyjna między skrajnymi nóżkami, ślizgacz na środkowej. Napięcie ślizgacza idzie od 0 do 5 V wraz z kątem. To nie jest enkoder. Ma koniec zakresu.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Rezystancja | często 10 kΩ. Napis na obudowie, na przykład 103, to 10 kΩ |
| Nóżki | dwie skrajne końce ścieżki, środkowa ślizgacz |
| Zakres ADC | 0–1023 na Uno przy 5 V |
| Prąd | 0,5 mA przy 10 kΩ i 5 V |

## Budowa i pinout

![Potencjometr: końce i ślizgacz](../images/potentiometer-pinout.svg)

Trzy nóżki w rzędzie. Środkowa to ślizgacz i idzie na A0. Skrajne są zamienne: zamiana odwraca kierunek pokrętła.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 1 | skrajna | 5 V |
| 2 | środkowa | ślizgacz, A0 |
| 3 | druga skrajna | GND |

## Zasada działania, krok po kroku

1. Ścieżka dostaje 5 V i masę.
2. Obrócenie przesuwa ślizgacz.
3. A0 widzi ułamek napięcia.

## Wzory

`volts = analogRead(A0) * 5.0 / 1024.0`. Przy PWM: `analogWrite(pin, analogRead(A0) / 4)`, bo ADC ma 0–1023, a PWM 0–255.

## Schemat podłączenia

![Ślizgacz na A0](../images/potentiometer-wiring.svg)

Skrajne na 5 V i GND, środek na A0. Na ESP32 zasilaj ścieżkę z 3,3 V, nie z 5 V.

| Arduino Uno | Potencjometr | Uwagi |
| --- | --- | --- |
| 5V | nóżka 1 | koniec ścieżki |
| A0 | nóżka 2 | ślizgacz |
| GND | nóżka 3 | drugi koniec |

Okablowanie i schemat ideowy: [lekcja 05](/pl/components/05-potentiometer-analog-input/).

## Przykładowy kod

Bez biblioteki.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  Serial.println(analogRead(A0));
  delay(50);
}
```

Obrócenie od zderzaka do zderzaka przechodzi skalę od około 0 do około 1023. Skok tylko w środkowym zakresie znaczy, że A0 jest na skrajnej nóżce. Kierunek odwrotny do oczekiwanego: zamień 5 V z GND.

## Ograniczenia i problemy

- Ma zderzaki. Nie kręć na siłę.
- Ścieżka 5 V na ADC ESP32 wychodzi poza 3,3 V.
- Zużyta ścieżka trzeszczy w jednym miejscu zakresu.

## Zastosowania

- Jasność diody PWM.
- Próg w programie.

## Źródła

- Lekcja w tym repozytorium: [lekcja 05](/pl/components/05-potentiometer-analog-input/).
