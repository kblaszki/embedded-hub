# Serwo SG90

## Podstawowe informacje

- Nazwa: mikroserwo.
- Model: klasa SG90, około 9 g.
- Typ: aktuator.
- Zastosowanie: kąt orczyka, ruch czujnika, zamek.
- Zasada działania: serwo samo trzyma kąt. Ty wysyłasz impuls co 20 ms. Około 1 ms to jeden skraj, około 2 ms to drugi. Środek to około 1,5 ms.
- Producent: serwo klasy SG90. Zestawy nie podają jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 4,8–6 V. Na biurku 5 V |
| Prąd | dziesiątki mA w ruchu, skok przy starcie i przy blokadzie orczyka. Pin 5 V z USB uciągnie jedno lekkie serwo |
| Sygnał | impuls 1–2 ms co 20 ms, poziom 5 V |
| Zakres | typowo około 180°. Mechaniczny zderzak jest wcześniej niż 0 i 180 w kodzie |

## Budowa i pinout

![SG90: brązowy, czerwony, pomarańczowy](../images/servo-sg90-pinout.svg)

Trzy przewody przy wtyczce. Brązowy albo czarny to masa, czerwony to 5 V, pomarańczowy albo żółty to sygnał. Kolory taniego serwa bywają inne. Sygnał jest tym, który idzie do GPIO, nie do szyny zasilania.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| GND | brązowy albo czarny | masa wspólna z płytką |
| +5V | czerwony | zasilanie silnika w serwie |
| SIG | pomarańczowy albo żółty | impuls kąta |

## Zasada działania, krok po kroku

1. Co 20 ms pin sygnałowy idzie w HIGH.
2. Czas HIGH wybiera kąt, od około 1000 µs do około 2000 µs.
3. Elektronika w serwie porównuje to z potencjometrem na osi i kręci silnikiem, aż się zgodzą.
4. Gdy impulsy ustaną, tanie SG90 puszcza pozycję.

## Wzory

Biblioteka Servo liczy impuls z kąta. Samemu:

`us = 1000 + angle * 1000 / 180`

`angle` 0 daje 1000 µs, 180 daje 2000 µs. Zderzak mechaniczny bywa przy 10° i 170°. Nie opieraj orczyka o koniec zakresu.

## Schemat podłączenia

![Uno: D9 do sygnału serwa](../images/servo-sg90-wiring.svg)

Sygnał na D9. Masa serwa musi być masą Uno. Przy dwóch serwach albo przy obciążeniu orczyka zasilanie bierz z osobnej szyny 5 V, nie z pinu 5 V.

| Arduino Uno | Serwo SG90 | Uwagi |
| --- | --- | --- |
| D9 | SIG | pomarańczowy |
| 5V | +5V | czerwony. Osobna szyna, gdy serwo ciężko pracuje |
| GND | GND | brązowy, wspólna masa |

Okablowanie i schemat ideowy: [lekcja 28](/pl/components/28-servo-sg90-and-stepper-28byj48/).

## Przykładowy kod

Biblioteka Servo jest w Arduino IDE. `tone()` na tym samym timerze potrafi jej przeszkadzać. Na Uno unikaj `tone()` razem z serwem.

```cpp
#include <Servo.h>

Servo arm;

void setup() {
  arm.attach(9);
  arm.write(90);
}

void loop() {}
```

Orczyk w środku zakresu znaczy, że sygnał i masa są dobre. Drganie przy 0 albo 180 znaczy, że komenda opiera się o zderzak. Cisza i brak ruchu to sygnał na przewodzie zasilania albo brak wspólnej masy.

## Ograniczenia i problemy

- Blokada orczyka grzeje silnik i resetuje USB.
- SG90 nie trzyma dużego momentu. To nie jest napęd koła.
- Na ESP32 biblioteka Servo z Uno często nie działa. Używasz `ledc` albo biblioteki pod ESP32, a sygnał zostaje na 3,3 V, co większość SG90 akceptuje.

## Zastosowania

- Skręt czujnika odległości.
- Zamek na orczyku.

## Źródła

- Lekcja w tym repozytorium: [lekcja 28](/pl/components/28-servo-sg90-and-stepper-28byj48/).
