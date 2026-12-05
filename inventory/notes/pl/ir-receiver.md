# Odbiornik IR 38 kHz

## Podstawowe informacje

- Nazwa: odbiornik podczerwieni z pilotów.
- Model: klasa VS1838B albo TSOP, moduł albo goła kostka. Kolejność nóżek na module i na gołej kostce bywa inna.
- Typ: sensor.
- Zastosowanie: odczyt przycisku z pilota.
- Zasada działania: reaguje na podczerwień puszczaną impulsami około 38 kHz. Zwykła żarówka i słońce tego nie udają, więc wyjście jest cyfrowe i już zdemodulowane. Pilot trzymany na stałe nie daje fali 38 kHz na pinie. Daje paczki bitów.
- Producent: element z zestawu. Goła kostka bywa VS1838B.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| Częstotliwość nośnej | 38 kHz |
| Wyjście | aktywne w stanie niskim, impulsy protokołu |
| Interfejs | jeden pin cyfrowy |

## Budowa i pinout

![Odbiornik IR: OUT, GND, VCC](../images/ir-receiver-pinout.svg)

Moduł: napisy S albo OUT, VCC, GND. Goła kostka VS1838B, soczewką do ciebie, nóżki w dół: zwykle OUT, GND, VCC od lewej. Inna kostka ma inną kolejność. Zła polaryzacja grzeje kopułkę w sekundę. Dotknij jej po pierwszym włączeniu.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| OUT | S na module, lewa nóżka typowego VS1838B | impulsy do D2 |
| GND | środek typowej kostki albo napis GND | masa |
| VCC | prawa nóżka typowej kostki albo napis VCC | 5 V |

Sprawdź nadruk albo notę kostki, zanim uwierzysz kolejności z tej notatki. Pomylone 5 V i GND nagrzewają odbiornik.

## Zasada działania, krok po kroku

1. Pilot wysyła paczkę impulsów na nośnej 38 kHz.
2. Odbiornik zdejmuje nośną i zostawia obwiednię na OUT.
3. Biblioteka mierzy długości impulsów i składa z nich kod przycisku.

## Schemat podłączenia

![Uno: D2 do OUT](../images/ir-receiver-wiring.svg)

OUT na D2, bo biblioteka IRremote lubi przerwanie. VCC z 5 V.

| Arduino Uno | Odbiornik IR 38 kHz | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | masa |
| D2 | OUT | sygnał |

Okablowanie i schemat ideowy: [lekcja 17](/pl/components/17-laser-and-ir-remote/).

## Przykładowy kod

Biblioteka IRremote. Wersje biblioteki zmieniają nazwy klas. Ten szkic jest pod IRremote 3.x: `IrReceiver`.

```cpp
#include <IRremote.hpp>

void setup() {
  Serial.begin(9600);
  IrReceiver.begin(2, DISABLE_LED_FEEDBACK);
}

void loop() {
  if (!IrReceiver.decode()) return;
  Serial.println(IrReceiver.decodedIRData.command, HEX);
  IrReceiver.resume();
}
```

Ten sam klawisz pilota daje ten sam bajt HEX. Inny klawisz daje inny bajt. Zero albo szum bez pilota to światło, które jednak niesie 38 kHz, albo zły pin. Kopułka gorąca po starcie: wyłącz zasilanie i zamień VCC z GND.

## Ograniczenia i problemy

- Świetlówka i słońce prosto w soczewkę skracają zasięg.
- Inny protokół pilota daje inny układ bitów. Zapisujesz kod, który widzisz, nie kod z przykładu z sieci.
- Dwa piloty naraz dają śmieci.

## Zastosowania

- Włączanie wyjścia wybranym klawiszem.
- Zmiana trybu robota.

## Źródła

- Lekcja w tym repozytorium: [lekcja 17](/pl/components/17-laser-and-ir-remote/).
