# Przycisk key switch

## Podstawowe informacje

- Nazwa: większy przycisk albo mały moduł przycisku.
- Model: key switch z zestawu. Bywa sam przycisk z nasadką albo płytka z pinem S.
- Typ: wejście.
- Zastosowanie: ten sam klik co tact switch, wygodniejszy pod palec.
- Zasada działania: styk zwiera sygnał do masy. Moduł z trzema pinami ma czasem własny rezystor. I tak czytasz go jako active-LOW.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Styk | chwilowy |
| Moduł 3-pin | VCC, GND, S |
| Goły przycisk | dwie strony, jak `pushbutton-tactile` |

## Budowa i pinout

![Key switch: S i GND](../images/key-switch-pinout.svg)

Jeśli widzisz trzy piny z napisami, użyj ich. Jeśli widzisz sam przycisk, traktuj go jak tact switch: dwie strony, pull-up, masa.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| S | napis S albo jedna strona | do D2 |
| GND | napis GND albo druga strona | masa |
| VCC | tylko moduł | 5 V, gdy płytka ma własny pull-up |

## Zasada działania, krok po kroku

1. W spoczynku pin jest w HIGH.
2. Wciśnięcie daje LOW.

## Schemat podłączenia

![D2 do S](../images/key-switch-wiring.svg)

D2 i GND. VCC tylko wtedy, gdy na płytce naprawdę jest trzeci pin.

| Arduino Uno | Przycisk key switch | Uwagi |
| --- | --- | --- |
| D2 | S | `INPUT_PULLUP` |
| GND | GND | wciśnięcie |

Okablowanie i schemat ideowy: [lekcja 03](/pl/components/03-button-input-pullup/).

## Przykładowy kod

Ten sam odczyt co przycisk taktowy.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT_PULLUP);
}

void loop() {
  Serial.println(digitalRead(2) == LOW ? "down" : "up");
  delay(50);
}
```

`down` przy trzymaniu. Jeśli moduł jest active-HIGH, napis będzie odwrotny i wtedy zostawiasz warunek, który zgadza się z palcem.

## Ograniczenia i problemy

- Moduł i goły przycisk mają inny zestaw pinów. Nie dokładaj 5 V do dwóch nóżek gołego przycisku.

## Zastosowania

- Wygodniejszy przycisk w obudowie.

## Źródła

- Lekcja w tym repozytorium: [lekcja 03](/pl/components/03-button-input-pullup/).
