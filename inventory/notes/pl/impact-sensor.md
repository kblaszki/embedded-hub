# Czujnik uderzenia

## Podstawowe informacje

- Nazwa: czujnik uderzenia.
- Model: moduł wstrząsowy z zestawu, osobny od `vibration-switch`.
- Typ: sensor.
- Zastosowanie: wykrycie upadku albo mocnego uderzenia w obudowę.
- Zasada działania: W środku jest krańcówka albo kulka, która przy mocnym wstrząsie na chwilę zwiera styki. Próg jest wyższy niż przy czujniku wibracji: lekkie puknięcie często nic nie robi.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Pobór prądu | typowo kilka–kilkanaście mA |
| Interfejs | cyfrowy DO, często active-LOW |
| Próg | potencjometr na płytce, jeśli jest |

## Budowa i pinout

![Pinout Czujnik uderzenia](../images/impact-sensor-pinout.svg)

Płytka ma rząd pinów z napisami VCC (albo +), GND (albo −) i S albo DO. Czwarty pin AO, jeśli jest, to surowy sygnał przed komparatorem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| DO | napis S albo DO | wyjście cyfrowe |
| GND | napis − albo GND | masa wspólna |

## Zasada działania, krok po kroku

1. W spoczynku styki są rozwarte.
2. Mocne uderzenie zwiera je na krótką chwilę.
3. DO powtarza ten impuls.

## Schemat podłączenia

![Uno: D2 do DO, Czujnik uderzenia](../images/impact-sensor-wiring.svg)

Na Uno DO wchodzi na D2. Gdy pin pływa w spoczynku, włącz `INPUT_PULLUP`. Krótki impuls łapiesz przerwaniem, bo pętla z `delay` go gubi.

| Arduino Uno | Czujnik uderzenia | Uwagi |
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

- Lekkie drganie silnika obok może być poniżej progu albo, przy złym montażu, dawać fałszywe alarmy.
- Impuls jest krótki. Czytaj go przerwaniem na D2.
- Kilka odbić kulki po jednym uderzeniu wygląda jak kilka zdarzeń.

## Zastosowania

- Alarm upadku urządzenia.
- Detekcja kolizji robota.

## Źródła

- Lekcja w tym repozytorium: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).
