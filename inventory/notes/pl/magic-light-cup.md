# Magic light cup

## Podstawowe informacje

- Nazwa: moduł przechyłu z diodą.
- Model: płytka z zestawu, cztery piny G, +, S, L. W pudełku bywają dwie sztuki, bo efekt „przelewania” widać na parze.
- Typ: sensor i dioda na jednej płytce.
- Zastosowanie: przechył, który gasi jedną diodę i zapala drugą.
- Zasada działania: styk przechyłu daje poziom na S. Dioda na L jest osobna. Sam moduł nie przelewa światła. To robi szkic: czyta S i ustawia PWM na L drugiej płytki.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| S | wyjście przechyłu |
| L | anoda diody, sterujesz jak zwykłą LED |
| Interfejs | GPIO, stan plus PWM |

## Budowa i pinout

![Light cup: G, +, S, L](../images/magic-light-cup-pinout.svg)

Cztery piny w rzędzie: G, +, S, L. Dioda i kulka albo rtęć są na płytce. Nie rozbieraj rurki.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| G | napis G | masa |
| + | napis + | 5 V |
| S | napis S | stan przechyłu |
| L | napis L | dioda, PWM |

## Zasada działania, krok po kroku

1. Przechylenie zmienia S.
2. Szkic czyta S jednej płytki.
3. PWM na L drugiej płytki rośnie, a na pierwszej maleje.

## Schemat podłączenia

![Uno: D2 do S, D9 do L](../images/magic-light-cup-wiring.svg)

Jedna płytka: S na D2, L na D9. Druga, jeśli jest: własne piny, wspólne + i G.

| Arduino Uno | Magic light cup | Uwagi |
| --- | --- | --- |
| 5V | + | zasilanie |
| GND | G | masa |
| D2 | S | przechył |
| D9 | L | PWM diody |

Okablowanie i schemat ideowy: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).

## Przykładowy kod

Bez biblioteki. Ten szkic steruje jedną płytką.

```cpp
void setup() {
  pinMode(2, INPUT);
  pinMode(9, OUTPUT);
}

void loop() {
  analogWrite(9, digitalRead(2) == LOW ? 255 : 0);
}
```

Dioda zapala się w jednej pozycji i gaśnie w drugiej. Jeśli jest odwrotnie, zamień warunek. Druga płytka dostaje przeciwny PWM, jeśli chcesz efekt przelania.

## Ograniczenia i problemy

- Rurka z rtęcią, jeśli to ten wariant, nie jest do rozbijania.
- Potrząsanie daje drgania S, tak jak przy czujniku przechyłu.

## Zastosowania

- Para płytek imitująca przelewanie światła.
- Kontrolka pozycji.

## Źródła

- Lekcja w tym repozytorium: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).
