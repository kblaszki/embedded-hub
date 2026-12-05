# LED RGB SMD

## Podstawowe informacje

- Nazwa: dioda RGB w obudowie SMD na płytce.
- Model: mały moduł z zestawu 45 czujników. Wspólna elektroda bywa inna niż na `rgb-led-module`.
- Typ: dioda.
- Zastosowanie: ten sam kolor, mniejsza płytka.
- Zasada działania: trzy struktury w jednej obudowie SMD. Piny R, G, B i wspólny. Bez napisu nie zgadniesz anody. Próba jednej kanału to rozstrzyga.
- Producent: moduł z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Piny | R, G, B, wspólny |
| Rezystor | na płytce albo 220 Ω z zewnątrz |
| Prąd | mniejsza struktura. Nie podawaj prądu jak na dużą diodę 5 mm bez rezystora |

## Budowa i pinout

![RGB SMD: R, G, B, COM](../images/rgb-led-smd-pinout.svg)

Napisy przy padach. Wspólny pin bywa opisany jako minus albo jako plus. Trzymaj się napisu.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| R | napis R | czerwony |
| G | napis G | zielony |
| B | napis B | niebieski |
| COM | wspólny | zgodnie z napisem |

## Zasada działania, krok po kroku

1. Podłączasz wspólny pin zgodnie z napisem.
2. Jeden kanał przez rezystor, jeśli płytka go nie ma.
3. Reszta jak przy module RGB.

## Schemat podłączenia

![Trzy kanały PWM](../images/rgb-led-smd-wiring.svg)

Te same piny D9, D10, D11.

| Arduino Uno | LED RGB SMD | Uwagi |
| --- | --- | --- |
| D9 | R | kanał |
| D10 | G | kanał |
| D11 | B | kanał |
| GND albo 5V | COM | jak na nadruku |

Okablowanie i schemat ideowy: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).

## Przykładowy kod

Ten sam szkic co `rgb-led-module`, po ustaleniu anody albo katody.

```cpp
void setup() {}

void loop() {
  analogWrite(11, 40);
}
```

Niebieski punkt znaczy, że B jest na D11 i wspólna elektroda jest zgodna ze szkicem katody. Ciemno: odwróć wspólny pin albo logikę.

## Ograniczenia i problemy

- Mała struktura nie znosi prądu dużej diody.
- Płytkę łatwo wpiąć odwrotnie w złącze, bo jest kwadratowa.

## Zastosowania

- Kolor tam, gdzie duży moduł się nie mieści.

## Źródła

- Lekcja w tym repozytorium: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).
