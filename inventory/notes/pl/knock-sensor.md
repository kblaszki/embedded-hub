# Czujnik stuknięcia

## Podstawowe informacje

- Nazwa: czujnik stuknięcia na dysku piezo.
- Model: płytka z dyskiem piezo i komparatorem, klasa zestawów 37-in-1.
- Typ: sensor.
- Zastosowanie: reakcja na puknięcie w stół albo w obudowę.
- Zasada działania: Dysk piezo daje impuls napięcia, gdy w niego stukniesz. Komparator na płytce zamienia ten impuls na poziom cyfrowy. To nie jest mikrofon do mowy.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Pobór prądu | typowo kilka–kilkanaście mA |
| Interfejs | cyfrowy DO, często active-LOW |
| Próg | potencjometr na płytce, jeśli jest |

## Budowa i pinout

![Pinout Czujnik stuknięcia](../images/knock-sensor-pinout.svg)

Płytka ma rząd pinów z napisami VCC (albo +), GND (albo −) i S albo DO. Czwarty pin AO, jeśli jest, to surowy sygnał przed komparatorem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| DO | napis S albo DO | wyjście cyfrowe |
| GND | napis − albo GND | masa wspólna |

## Zasada działania, krok po kroku

1. Stuknięcie zgina dysk piezo i powstaje krótki impuls napięcia.
2. Komparator porównuje go z progiem potencjometru.
3. DO zmienia stan na czas impulsu, zwykle kilka milisekund.

## Schemat podłączenia

![Uno: D2 do DO, Czujnik stuknięcia](../images/knock-sensor-wiring.svg)

Na Uno DO wchodzi na D2. Gdy pin pływa w spoczynku, włącz `INPUT_PULLUP`. Krótki impuls łapiesz przerwaniem, bo pętla z `delay` go gubi.

| Arduino Uno | Czujnik stuknięcia | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | DO | sygnał |

Okablowanie i schemat ideowy: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).

## Przykładowy kod

Interfejs to pin GPIO. Biblioteka nie jest potrzebna. Ten szkic łapie zbocze na D2 i trzyma flagę, aż pętla ją wypisze.

```cpp
constexpr uint8_t PIN_DO = 2;
volatile bool hit = false;

void onEdge() { hit = true; }

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(PIN_DO), onEdge, CHANGE);
}

void loop() {
  if (hit) {
    hit = false;
    Serial.println(digitalRead(PIN_DO) == LOW ? "closed" : "open");
  }
}
```

`closed` oznacza, że pin jest w LOW. Na modułach z komparatorem kierunek zależy od potencjometru: przekręć go, aż spoczynek będzie stabilny, a zdarzenie zmieni linijkę.

## Ograniczenia i problemy

- Samo poruszenie płytki w powietrzu prawie nic nie daje. Stuknij w powierzchnię, do której moduł jest przykręcony.
- Potencjometr ustawiony za czuło łapie kroki w pokoju. Za tępo nie widzi stuknięcia.
- AO, jeśli jest, to surowy przebieg piezo i bywa wyższy niż 5 V w szczycie. Do GPIO bierz DO.

## Zastosowania

- Włącznik na puknięcie.
- Licznik uderzeń.

## Źródła

- Lekcja w tym repozytorium: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).
