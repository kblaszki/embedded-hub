# Moduł Halla magnetyczny

## Podstawowe informacje

- Nazwa: cyfrowy moduł pola magnetycznego.
- Model: osobna płytka z zestawu 45 czujników, obok `hall-switch`.
- Typ: sensor.
- Zastosowanie: ten sam użytek co przełącznik Halla: magnes, obroty, zamknięcie.
- Zasada działania: To drugi, osobny w zestawie, cyfrowy czujnik Halla. Działa tak jak `hall-switch`: pole magnesu przełącza DO. Różnica jest w płytce i progu, nie w zasadzie.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Pobór prądu | typowo kilka–kilkanaście mA |
| Interfejs | cyfrowy DO, często active-LOW |
| Próg | potencjometr na płytce, jeśli jest |

## Budowa i pinout

![Pinout Moduł Halla magnetyczny](../images/hall-magnetic-pinout.svg)

Płytka ma rząd pinów z napisami VCC (albo +), GND (albo −) i S albo DO. Czwarty pin AO, jeśli jest, to surowy sygnał przed komparatorem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| DO | napis S albo DO | wyjście cyfrowe |
| GND | napis − albo GND | masa wspólna |

## Zasada działania, krok po kroku

1. Czujnik Halla na płytce widzi składową pola prostopadłą do swojej powierzchni.
2. Komparator zamienia to na poziom DO.
3. Magnes trzeba zbliżyć czołem, nie tylko położyć obok krawędzi.

## Schemat podłączenia

![Uno: D2 do DO, Moduł Halla magnetyczny](../images/hall-magnetic-wiring.svg)

Na Uno DO wchodzi na D2. Gdy pin pływa w spoczynku, włącz `INPUT_PULLUP`. Krótki impuls łapiesz przerwaniem, bo pętla z `delay` go gubi.

| Arduino Uno | Moduł Halla magnetyczny | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | DO | sygnał |

Okablowanie i schemat ideowy: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).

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

- Dwie płytki Halla z jednego zestawu mają różne progi. Nie zakładaj, że potencjometr z jednej pasuje do drugiej.
- Metal stalowy bez magnesu zwykle nie wystarcza.
- Zamiana z modułem analogowym (`hall-linear`, `hall-analog`) daje na DO stały poziom albo śmieci, bo tamten pin to napięcie, nie styk.

## Zastosowania

- Zapasowy czujnik magnesu obok `hall-switch`.
- Krańcówka pokrywy.

## Źródła

- Lekcja w tym repozytorium: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).
