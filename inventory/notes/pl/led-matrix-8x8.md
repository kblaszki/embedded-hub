# Matryca 8×8 MAX7219

## Podstawowe informacje

- Nazwa: matryca LED 8×8 ze sterownikiem.
- Model: moduł z układem MAX7219.
- Typ: wyświetlacz.
- Zastosowanie: ikona, licznik, krótka animacja.
- Zasada działania: MAX7219 sam multipleksuje 64 diody. Ty wysyłasz bajty po SPI. Podłączenie od strony DOUT zostawia matrycę ciemną, bo to jest wyjście do następnego modułu.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Prąd | przy jasności 15 i pełnej matrycy rzędu setek mA. Na USB trzymaj jasność nisko |
| Interfejs | SPI: DIN, CLK, CS (LOAD) |
| Łańcuch | DOUT jednego modułu wchodzi w DIN następnego |

## Budowa i pinout

![MAX7219 od strony IN: VCC, GND, DIN, CS, CLK](../images/led-matrix-8x8-pinout.svg)

Dwa rzędy pinów. Ten od strony napisu IN to wejście: VCC, GND, DIN, CS, CLK. Rząd OUT powtarza sygnał dalej. CS bywa opisany jako LOAD.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | strona IN | 5 V |
| GND | strona IN | masa |
| DIN | strona IN, nie DOUT | dane, MOSI |
| CS | napis CS albo LOAD | zatrzask |
| CLK | strona IN | zegar |

## Zasada działania, krok po kroku

1. Bajty wchodzą w DIN z taktem CLK.
2. Zbocze na CS zatrzaskuje dane na diody.
3. Układ sam przełącza wiersze tak szybko, że oko widzi stały obraz.
4. Jasność jest rejestrem, nie prądem z pinu Arduino.

## Schemat podłączenia

![Uno: D11, D13, D10](../images/led-matrix-8x8-wiring.svg)

Na Uno: DIN na D11, CLK na D13, CS na D10. To są piny sprzętowego SPI.

| Arduino Uno | Matryca 8×8 MAX7219 | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie matrycy |
| GND | GND | wspólna masa |
| D11 | DIN | MOSI, strona IN |
| D13 | CLK | SCK |
| D10 | CS | LOAD |

Okablowanie i schemat ideowy: [lekcja 19](/pl/components/19-led-matrix-8x8-max7219/).

## Przykładowy kod

Biblioteka LedControl (Eberhard Fahle). Jasność 3 jest bezpieczna na USB.

```cpp
#include <LedControl.h>

LedControl lc(11, 13, 10, 1);

void setup() {
  lc.shutdown(0, false);
  lc.setIntensity(0, 3);
  lc.clearDisplay(0);
  lc.setLed(0, 0, 0, true);
}

void loop() {}
```

Jedna zapalona dioda w rogu znaczy, że strona IN i kolejność pinów są dobre. Cała matryca ciemna przy jasności 0 albo przy `shutdown` włączonym. Lustrzane odbicie ikony to obrócony moduł, nie zły pin.

## Ograniczenia i problemy

- Podłączenie do DOUT nic nie zapala.
- Jasność 15 i pełny obraz przeciążają USB.
- Drugi moduł w łańcuchu dostaje dane dopiero, gdy w konstruktorze podasz `numDevices` większe niż 1.

## Zastosowania

- Ikona statusu.
- Pasek poziomu z ośmiu diod.

## Źródła

- Lekcja w tym repozytorium: [lekcja 19](/pl/components/19-led-matrix-8x8-max7219/).
