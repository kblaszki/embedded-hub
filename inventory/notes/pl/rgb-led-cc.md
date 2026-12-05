# LED RGB, wspólna katoda

## Podstawowe informacje

- Nazwa: dioda RGB ze wspólną katodą.
- Model: cztery nóżki, najdłuższa to wspólna katoda. Moduł na płytce może być anodą. Test jest w krokach.
- Typ: dioda.
- Zastosowanie: jeden punkt o wybranym kolorze.
- Zasada działania: trzy diody w jednej soczewce. Wspólna katoda na masie. HIGH na kanale, przez własny rezystor, zapala ten kolor. Wspólny rezystor na katodzie miesza jasności.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Nóżki | najdłuższa wspólna. Przy niej zwykle czerwona, naprzeciw zielona albo niebieska. Sprawdź próbą |
| Rezystor | 220 Ω na każdy kanał |
| PWM | trzy piny z tyldą, na przykład D9, D10, D11 |
| Wspólna anoda | najdłuższa na 5 V, kolor zapala LOW |

## Budowa i pinout

![RGB: R, G, B i wspólna katoda](../images/rgb-led-cc-pinout.svg)

Najdłuższa nóżka to wspólna. Pozostałe to R, G i B. Która jest która, wychodzi z próby: po kolei HIGH przez rezystor, katoda na masie.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| COM | najdłuższa nóżka | katoda do GND |
| R | kanał czerwony | przez 220 Ω do D9 |
| G | kanał zielony | przez 220 Ω do D10 |
| B | kanał niebieski | przez 220 Ω do D11 |

## Zasada działania, krok po kroku

1. Wspólną nóżkę łączysz z masą.
2. Każdy kolor dostaje własny rezystor i pin PWM.
3. `analogWrite` od 0 do 255 miesza jasności.

## Schemat podłączenia

![D9, D10, D11 i GND](../images/rgb-led-cc-wiring.svg)

Jeśli przy tej próbie nic nie świeci, a świeci gdy wspólna nóżka jest na 5 V i pin jest LOW, masz wspólną anodę. Zostaw anodę na 5 V i odwróć logikę.

| Arduino Uno | LED RGB, wspólna katoda | Uwagi |
| --- | --- | --- |
| D9 | R | 220 Ω |
| D10 | G | 220 Ω |
| D11 | B | 220 Ω |
| GND | COM | wspólna katoda |

Okablowanie i schemat ideowy: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).

## Przykładowy kod

Trzy PWM. Biblioteka nie jest potrzebna.

```cpp
void setup() {
  pinMode(9, OUTPUT);
  pinMode(10, OUTPUT);
  pinMode(11, OUTPUT);
}

void loop() {
  analogWrite(9, 80);
  analogWrite(10, 0);
  analogWrite(11, 80);
  delay(500);
  analogWrite(9, 0);
  analogWrite(11, 0);
  delay(500);
}
```

Fiolet co pół sekundy znaczy, że czerwony i niebieski są na D9 i D11. Inny kolor znaczy przestawione kanały. Zamień piny w kodzie, aż fiolet będzie fioletem.

## Ograniczenia i problemy

- Jeden rezystor na wspólną nóżkę zmienia kolor wraz z liczbą zapalonych kanałów.
- Niebieski ma wyższe Vf i przy tej samej wartości PWM bywa jaśniejszy albo ciemniejszy niż czerwony.
- Wspólna anoda z tym szkicem świeci dopełnienie.

## Zastosowania

- Stan w kolorze.
- Mieszanie barw z trzech potencjometrów.

## Źródła

- Lekcja w tym repozytorium: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).
