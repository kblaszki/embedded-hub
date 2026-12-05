# Moduł LED RGB

## Podstawowe informacje

- Nazwa: dioda RGB na płytce.
- Model: moduł z pinami R, G, B i wspólnym. Wspólna bywa katodą albo anodą. Nadruk rozstrzyga.
- Typ: dioda.
- Zastosowanie: kolor bez lutowania czterech nóżek.
- Zasada działania: jak `rgb-led-cc`, tylko wspólny pin jest opisany. Część płytek ma już rezystory. Druga warstwa 220 Ω tylko przyciemnia.
- Producent: moduł z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V przez rezystor, jeśli płytka go nie ma |
| Piny | R, G, B, wspólny − albo + |
| PWM | trzy kanały |

## Budowa i pinout

![Moduł RGB: R, G, B i wspólny](../images/rgb-led-module-pinout.svg)

Napisy R, G, B i minus albo plus. Minus to wspólna katoda. Plus to wspólna anoda.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| R | napis R | czerwony |
| G | napis G | zielony |
| B | napis B | niebieski |
| − / + | wspólny | GND albo 5 V, zgodnie z napisem |

## Zasada działania, krok po kroku

1. Wspólny pin zgodnie z napisem: minus do GND, plus do 5 V.
2. Kanały dostają PWM.
3. Przy wspólnej anodzie świeci stan niski.

## Schemat podłączenia

![Trzy PWM i wspólny pin](../images/rgb-led-module-wiring.svg)

Dla wspólnej katody jak w tabeli. Dla anody wspólny pin na 5 V, a w kodzie `255 - wartość`.

| Arduino Uno | Moduł LED RGB | Uwagi |
| --- | --- | --- |
| D9 | R | 220 Ω, jeśli na płytce go nie ma |
| D10 | G | 220 Ω |
| D11 | B | 220 Ω |
| GND | − | wspólna katoda. Przy anodzie ten pin to 5 V |

Okablowanie i schemat ideowy: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).

## Przykładowy kod

Szkic wspólnej katody. Przy anodzie odejmij wartość od 255.

```cpp
void setup() {}

void loop() {
  analogWrite(9, 40);
  analogWrite(10, 40);
  analogWrite(11, 0);
}
```

Żółty punkt to czerwony i zielony. Inna barwa to zamienione R i G. Brak światła przy wspólnym pinie na masie i ciepłych rezystorach: to anoda, daj wspólny pin na 5 V.

## Ograniczenia i problemy

- Drugi rezystor, gdy płytka już go ma, tylko ściemnia.
- Anoda i katoda nie dzielą jednego szkicu bez odwrócenia.

## Zastosowania

- Kolor statusu na module, bez szukania najdłuższej nóżki.

## Źródła

- Lekcja w tym repozytorium: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).
