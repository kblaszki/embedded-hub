# Czujnik przechyłu

## Podstawowe informacje

- Nazwa: czujnik przechyłu z kulką.
- Model: moduł z kulką, często na małej płytce z zestawu.
- Typ: sensor.
- Zastosowanie: alarm przewrócenia, orientacja zabawki, blokada pracy do góry nogami.
- Zasada działania: W środku jest kulka, która przy pochyleniu zwiera albo rozwiera styki. To stan, nie impuls. Leży tak, jak go zostawisz.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Pobór prądu | typowo kilka–kilkanaście mA |
| Interfejs | cyfrowy DO, często active-LOW |
| Próg | potencjometr na płytce, jeśli jest |

## Budowa i pinout

![Pinout Czujnik przechyłu](../images/tilt-switch-pinout.svg)

Płytka ma rząd pinów z napisami VCC (albo +), GND (albo −) i S albo DO. Czwarty pin AO, jeśli jest, to surowy sygnał przed komparatorem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| DO | napis S albo DO | wyjście cyfrowe |
| GND | napis − albo GND | masa wspólna |

## Zasada działania, krok po kroku

1. W jednej pozycji kulka siedzi na stykach i je zwiera.
2. Po przechyleniu kulka odjeżdża i obwód się rozwiera.
3. Wyjście modułu trzyma ten stan, dopóki znów nie przekręcisz płytki.

## Schemat podłączenia

![Uno: D2 do DO, Czujnik przechyłu](../images/tilt-switch-wiring.svg)

Na Uno DO wchodzi na D2. To stan, nie impuls, więc wystarczy `digitalRead` w pętli. Gdy pin pływa, włącz `INPUT_PULLUP`.

| Arduino Uno | Czujnik przechyłu | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | DO | sygnał |

Okablowanie i schemat ideowy: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).

## Przykładowy kod

Interfejs to pin GPIO. Biblioteka nie jest potrzebna. Szkic wypisuje stan co 200 ms i pomija drgania kulki.

```cpp
constexpr uint8_t PIN_DO = 2;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
}

void loop() {
  Serial.println(digitalRead(PIN_DO) == LOW ? "closed" : "open");
  delay(200);
}
```

`closed` oznacza, że pin jest w LOW i kulka trzyma styki. Po przechyleniu linijka zmienia się na `open` i zostaje, aż obrócisz czujnik z powrotem.

## Ograniczenia i problemy

- Kulka odbija się przy potrząsaniu i daje serię zwarć. Do alarmu licz stan utrzymany przez kilkadziesiąt milisekund.
- Kąt zadziałania jest przypadkowy, rzędu dziesiątek stopni, i zależy od egzemplarza.
- Styki iskrzą. Przy szybkim zliczaniu bez przerwania albo bez filtru naliczysz wielokrotności.

## Zastosowania

- Alarm, gdy robot leży na boku.
- Wyłączenie grzania po przewróceniu obudowy.

## Źródła

- Lekcja w tym repozytorium: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).
