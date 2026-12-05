# Enkoder obrotowy

## Podstawowe informacje

- Nazwa: enkoder obrotowy z przyciskiem.
- Model: moduł z pinami CLK, DT, SW, VCC, GND.
- Typ: wejście.
- Zastosowanie: pokrętło menu, licznik, głośność. Obrót nie ma końca skali.
- Zasada działania: dwa styki, CLK i DT, zwierają się z przesunięciem. Który spadł pierwszy, mówi o kierunku. To nie jest potencjometr. Nie ma napięcia proporcjonalnego do kąta.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V, zasila pull-upy na płytce, jeśli są |
| Interfejs | dwa sygnały kwadraturowe i styk SW |
| Detent | zwykle 20 pozycji na obrót. Każda daje kilka zboczy |
| SW | active-LOW |

## Budowa i pinout

![Enkoder: CLK, DT, SW, VCC, GND](../images/rotary-encoder-pinout.svg)

Piny są podpisane. CLK bywa opisany jako A albo C1, DT jako B albo C2. SW jest pod osią.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | 5 V |
| GND | napis GND | masa |
| CLK | napis CLK albo A | sygnał A, na D2 |
| DT | napis DT albo B | sygnał B, na D3 |
| SW | napis SW | przycisk osi, na D4 |

## Zasada działania, krok po kroku

1. W spoczynku CLK i DT stoją w HIGH, jeśli jest pull-up.
2. Przekręcenie o jeden ząbek zrzuca CLK, a DT jest jeszcze HIGH albo już LOW.
3. Stan DT w chwili zbocza CLK wybiera plus albo minus.
4. Wciśnięcie osi zwiera SW do masy.

## Schemat podłączenia

![Uno: D2 CLK, D3 DT, D4 SW](../images/rotary-encoder-wiring.svg)

CLK na D2, bo to przerwanie INT0. DT na D3. SW na D4 z pull-upem.

| Arduino Uno | Enkoder obrotowy | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | masa |
| D2 | CLK | przerwanie |
| D3 | DT | kierunek |
| D4 | SW | przycisk |

Okablowanie i schemat ideowy: [lekcja 08](/pl/components/08-rotary-encoder/).

## Przykładowy kod

Bez biblioteki. Jeden ząbek bywa czterema zboczami. Ten szkic liczy zbocze CLK i patrzy na DT.

```cpp
constexpr uint8_t PIN_CLK = 2;
constexpr uint8_t PIN_DT = 3;
constexpr uint8_t PIN_SW = 4;
volatile int count = 0;

void onClk() {
  count += digitalRead(PIN_DT) == HIGH ? 1 : -1;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_CLK, INPUT_PULLUP);
  pinMode(PIN_DT, INPUT_PULLUP);
  pinMode(PIN_SW, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(PIN_CLK), onClk, FALLING);
}

void loop() {
  Serial.print(count);
  Serial.print(" ");
  Serial.println(digitalRead(PIN_SW) == LOW ? "push" : "-");
  delay(100);
}
```

Licznik rośnie w jedną stronę i maleje w drugą. Jeśli jeden ząbek dodaje 4, dzielisz przez 4 albo łapiesz tylko co czwarte zbocze. `push` to wciśnięta oś. Licznik, który skacze w obie strony na jednym ząbku, ma zamienione CLK z DT albo brak pull-upu.

## Ograniczenia i problemy

- Styki drgają. Szybkie kręcenie gubi kroki, gdy w przerwaniu robisz `Serial`.
- To nie pamięta pozycji po resecie. Zero jest tam, gdzie byłeś przy starcie.
- Na ESP32 piny przerwań są inne. D2 z Uno nie istnieje.

## Zastosowania

- Menu: obrót zmienia pozycję, wciśnięcie zatwierdza.
- Ustawianie progu bez potencjometru.

## Źródła

- Lekcja w tym repozytorium: [lekcja 08](/pl/components/08-rotary-encoder/).
