# Klawiatura 4×4

## Podstawowe informacje

- Nazwa: klawiatura membranowa 4×4.
- Model: 16 styków w matrycy, osiem przewodów w taśmie.
- Typ: wejście.
- Zastosowanie: PIN, menu, prosta konsola.
- Zasada działania: nie ma pinu zasilania. Wciśnięcie zwiera jeden wiersz z jedną kolumną. Żeby wiedzieć który, wystawiasz LOW na jeden wiersz i czytasz kolumny.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Zasilanie | brak. Styki są bierne |
| Interfejs | 8 pinów GPIO, 4 wiersze i 4 kolumny |
| Układ taśmy | przy taśmie na dole piny 1–4 to R1–R4, piny 5–8 to C1–C4 |

## Budowa i pinout

![Taśma 4×4: R1–R4, potem C1–C4](../images/keypad-4x4-pinout.svg)

Taśma ma osiem żył. Nie są podpisane literami. Liczysz od lewej, patrząc na przód klawiatury, taśma w dół.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 1 R1 | pierwsza żyła od lewej | wiersz 1 |
| 2 R2 | druga | wiersz 2 |
| 3 R3 | trzecia | wiersz 3 |
| 4 R4 | czwarta | wiersz 4 |
| 5 C1 | piąta | kolumna 1 |
| 6 C2 | szósta | kolumna 2 |
| 7 C3 | siódma | kolumna 3 |
| 8 C4 | ósma | kolumna 4 |

## Zasada działania, krok po kroku

1. Kolumny stoją na `INPUT_PULLUP`.
2. Na jeden wiersz podajesz LOW, reszta wierszy jest na HIGH albo jako wejścia.
3. Kolumna, która spadła do LOW, jest wciśnięta na skrzyżowaniu z tym wierszem.
4. Powtarzasz to dla czterech wierszy.

## Schemat podłączenia

![Uno: osobny przewód na każdą żyłę taśmy](../images/keypad-4x4-wiring.svg)

D2–D5 to wiersze, D6–D9 to kolumny. Zasilania nie podłączasz.

| Arduino Uno | Klawiatura 4×4 | Uwagi |
| --- | --- | --- |
| D2 | R1 | wiersz 1 |
| D3 | R2 | wiersz 2 |
| D4 | R3 | wiersz 3 |
| D5 | R4 | wiersz 4 |
| D6 | C1 | kolumna 1 |
| D7 | C2 | kolumna 2 |
| D8 | C3 | kolumna 3 |
| D9 | C4 | kolumna 4 |

Okablowanie i schemat ideowy: [lekcja 09](/pl/components/09-keypad-4x4/).

## Przykładowy kod

Biblioteka Keypad (Mark Stanley, Alexander Brevig) skanuje matrycę za ciebie.

```cpp
#include <Keypad.h>

const byte ROWS = 4;
const byte COLS = 4;
char keys[ROWS][COLS] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};
byte rowPins[ROWS] = {2, 3, 4, 5};
byte colPins[COLS] = {6, 7, 8, 9};
Keypad pad(keys, rowPins, colPins, ROWS, COLS);

void setup() { Serial.begin(9600); }

void loop() {
  char key = pad.getKey();
  if (key) Serial.println(key);
}
```

Znak w Serialu to klawisz. Cisza przy wciśnięciu oznacza złą kolejność taśmy: zamień wiersze z kolumnami w `rowPins` i `colPins` i sprawdź ponownie. Litery A–D są po prawej stronie, nie na górze.

## Ograniczenia i problemy

- Dwa klawisze naraz dają fałszywe skrzyżowanie, bo matryca nie ma diod.
- Taśma włożona odwrotnie mapuje zupełnie inne znaki.
- Osiem pinów zajmuje dużo GPIO. Na małej płytce zostaje mało wolnych linii.

## Zastosowania

- Zamek na PIN.
- Wybór opcji w menu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 09](/pl/components/09-keypad-4x4/).
