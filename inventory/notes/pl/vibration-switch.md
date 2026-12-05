# Czujnik wibracji

## Podstawowe informacje

- Nazwa: czujnik wibracji ze sprężynką.
- Model: moduł ze sprężynowym zestykiem.
- Typ: sensor.
- Zastosowanie: wykrycie puknięcia w obudowę, alarm przenoszenia urządzenia.
- Zasada działania: Cienka sprężyna wewnątrz na chwilę dotyka obudowy, gdy płytkę potrząśniesz. Impuls trwa kilka milisekund i sam wraca.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Pobór prądu | typowo kilka–kilkanaście mA |
| Interfejs | cyfrowy DO, często active-LOW |
| Próg | potencjometr na płytce, jeśli jest |

## Budowa i pinout

![Pinout Czujnik wibracji](../images/vibration-switch-pinout.svg)

Płytka ma rząd pinów z napisami VCC (albo +), GND (albo −) i S albo DO. Czwarty pin AO, jeśli jest, to surowy sygnał przed komparatorem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| DO | napis S albo DO | wyjście cyfrowe |
| GND | napis − albo GND | masa wspólna |

## Zasada działania, krok po kroku

1. W spoczynku sprężyna wisi i styki są rozwarte.
2. Wstrząs dotyka sprężyną obudowy na kilka milisekund.
3. Moduł przenosi to na DO jako krótki impuls.

## Schemat podłączenia

![Uno: D2 do DO, Czujnik wibracji](../images/vibration-switch-wiring.svg)

Na Uno DO wchodzi na D2. Gdy pin pływa w spoczynku, włącz `INPUT_PULLUP`. Krótki impuls łapiesz przerwaniem, bo pętla z `delay` go gubi.

| Arduino Uno | Czujnik wibracji | Uwagi |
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

- Delikatne poruszenie może nie zewrzeć sprężyny. Potrzebne jest wyraźne stuknięcie.
- Impuls bywa krótszy niż jeden obrót `loop` z `delay`. Bez przerwania go nie zobaczysz.
- Jedno stuknięcie daje kilka drgań sprężyny. Zliczaj zdarzenia z martwym czasem około 50 ms.

## Zastosowania

- Alarm „ktoś przesunął skrzynkę”.
- Licznik stuknięć w blat.

## Źródła

- Lekcja w tym repozytorium: [lekcja 10](/pl/components/10-motion-shock-tilt-switches/).
