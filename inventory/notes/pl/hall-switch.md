# Cyfrowy czujnik Halla

## Podstawowe informacje

- Nazwa: cyfrowy przełącznik Halla.
- Model: mały moduł z czujnikiem Halla i zwykle komparatorem.
- Typ: sensor.
- Zastosowanie: wykrycie magnesu, licznik obrotów, krańcówka bez styku.
- Zasada działania: Półprzewodnik w polu magnesu przełącza wyjście. Reaguje na biegun, nie na zwykłe zbliżenie metalu. Po odsunięciu magnesu wraca sam.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Pobór prądu | typowo kilka–kilkanaście mA |
| Interfejs | cyfrowy DO, często active-LOW |
| Próg | potencjometr na płytce, jeśli jest |

## Budowa i pinout

![Pinout Cyfrowy czujnik Halla](../images/hall-switch-pinout.svg)

Płytka ma rząd pinów z napisami VCC (albo +), GND (albo −) i S albo DO. Czwarty pin AO, jeśli jest, to surowy sygnał przed komparatorem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| DO | napis S albo DO | wyjście cyfrowe |
| GND | napis − albo GND | masa wspólna |

## Zasada działania, krok po kroku

1. Bez magnesu wyjście trzyma stan spoczynku.
2. Zbliżenie właściwego bieguna przełącza czujnik.
3. Odsunięcie magnesu przywraca spoczynek. To nie jest zatrzask.

## Schemat podłączenia

![Uno: D2 do DO, Cyfrowy czujnik Halla](../images/hall-switch-wiring.svg)

Na Uno DO wchodzi na D2. Gdy pin pływa w spoczynku, włącz `INPUT_PULLUP`. Krótki impuls łapiesz przerwaniem, bo pętla z `delay` go gubi.

| Arduino Uno | Cyfrowy czujnik Halla | Uwagi |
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

- Zły biegun magnesu może w ogóle nie przełączyć czujnika unipolarnego.
- Magnes za daleko albo za słaby zostawia DO w spoczynku. Zaczynaj od kilku milimetrów.
- Obok silnika prądu stałego pole zakłóca odczyt.

## Zastosowania

- Licznik obrotów koła z magnesem na szprysze.
- Czujnik zamknięcia drzwiczek.

## Źródła

- Lekcja w tym repozytorium: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).
