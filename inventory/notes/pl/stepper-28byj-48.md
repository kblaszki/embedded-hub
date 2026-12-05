# Silnik krokowy 28BYJ-48

## Podstawowe informacje

- Nazwa: silnik krokowy z przekładnią.
- Model: 28BYJ-48, wersja 5 V.
- Typ: aktuator.
- Zastosowanie: powolny, powtarzalny obrót: roleta, wskazówka, podajnik.
- Zasada działania: silnik nie kręci się od samego napięcia na dwóch przewodach. Ma cztery cewki i wspólną końcówkę. Kręci się, gdy cewki włączasz po kolei. Obróty liczysz z kroków, nie z enkodera.
- Producent: silnik klasy 28BYJ-48. Zestaw nie podaje jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie cewek | 5 V |
| Prąd | około 200–300 mA przy dwóch włączonych fazach. Nie z pinu GPIO |
| Kroki | wewnątrz 32 kroki na obrót, przekładnia około 64:1, w praktyce około 2048 kroków półpełnych na obrót wału |
| Złącze | pięć przewodów do płytki ULN2003 |

## Budowa i pinout

![28BYJ-48: pięć przewodów, czerwony wspólny](../images/stepper-28byj-48-pinout.svg)

Wtyczka ma pięć żył. Czerwony pośrodku to wspólne 5 V cewek. Dwa z lewej i dwa z prawej to końce cewek. Nie wpinaj tego w GPIO. Wtyczka wchodzi w gniazdo płytki `uln2003-stepper-driver`.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| COM | czerwony, środek wtyczki | wspólne 5 V cewek |
| Cewki | cztery pozostałe kolory | końce faz, przez ULN2003 |

## Zasada działania, krok po kroku

1. ULN2003 włącza jedną albo dwie cewki do masy.
2. Kolejność faz przesuwa wirnik o ułamek stopnia.
3. Odwrócenie kolejności kręci wał w drugą stronę.
4. Zatrzymanie z włączoną cewką grzeje silnik i trzyma pozycję. Wyłączenie cewek puszcza wał.

## Wzory

Przy bibliotece Stepper i 2048 krokach na obrót:

`steps = revolutions * 2048`

Tania przekładnia bywa bliżej 2038 niż 2048. Do pełnego obrotu raz zmierz, ile kroków wraca do kreski.

## Schemat podłączenia

![Silnik wchodzi w płytkę ULN2003](../images/stepper-28byj-48-wiring.svg)

Silnik wpinasz w ULN2003. Płytkę sterownika zasilasz z 5 V, a IN1–IN4 dostają D4–D7. Szczegóły pinów sterownika są w nocie `uln2003-stepper-driver`.

| 28BYJ-48 | ULN2003 | Uwagi |
| --- | --- | --- |
| wtyczka silnika | gniazdo ULN2003 | pięć żył, czerwień w środek gniazda |

Okablowanie i schemat ideowy: [lekcja 28](/pl/components/28-servo-sg90-and-stepper-28byj48/).

## Przykładowy kod

Szkic jest na pinach sterownika, bo sam silnik nie ma logiki. Biblioteka Stepper jest w Arduino IDE. Kolejność pinów 8, 10, 9, 11 w starszych przykładach nie pasuje do tej lekcji. Tu jest D4, D6, D5, D7, bo tak układa się półkrok na IN1–IN4.

```cpp
#include <Stepper.h>

Stepper motor(2048, 4, 6, 5, 7);

void setup() {
  motor.setSpeed(10);
  motor.step(2048);
}

void loop() {}
```

Jeden obrót wału i postój znaczy, że wtyczka i kolejność IN są dobre. Buczenie bez ruchu to zła kolejność pinów albo za wysokie `setSpeed`. Ciepły silnik po postoju z włączonymi cewkami jest normalny. Odłącz fazy, gdy ma stać długo.

## Ograniczenia i problemy

- GPIO Uno nie udźwignie cewek. Bez ULN2003 nie podłączaj.
- Prędkość powyżej kilkunastu obrotów na minutę gubi kroki.
- Przekładnia ma luz. Krok w tył nie wraca idealnie w to samo miejsce.
- Wał ręcznie da się przekręcić, ale nie rób tego przy włączonych cewkach.

## Zastosowania

- Roleta albo wskazówka o zadany kąt.
- Powolny stół obrotowy.

## Źródła

- Lekcja w tym repozytorium: [lekcja 28](/pl/components/28-servo-sg90-and-stepper-28byj48/).
