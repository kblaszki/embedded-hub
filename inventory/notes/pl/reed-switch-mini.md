# Mini kontaktron

## Podstawowe informacje

- Nazwa: kontaktron, mała płytka.
- Model: szklana rurka ze stykami na małym module z zestawu.
- Typ: sensor.
- Zastosowanie: wykrycie magnesu przy drzwiach, oknie, pokrywie.
- Zasada działania: dwa styki w rurce zwierają się, gdy zbliżysz magnes. Nie potrzebują Halla. Po odsunięciu magnesu sprężynują z powrotem.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie modułu | 5 V, jeśli na płytce jest rezystor albo komparator |
| Sam styk | bierny. Znosi mały prąd, nie cewkę przekaźnika |
| Interfejs | cyfrowy, zwarcie albo rozwarcie |
| Zasięg | kilka–kilkanaście milimetrów, zależy od magnesu |

## Budowa i pinout

![Mini kontaktron: VCC, DO, GND](../images/reed-switch-mini-pinout.svg)

Mała płytka, rurka leży na wierzchu. Piny VCC, GND i DO (albo S) są podpisane. Goła rurka bez płytki ma tylko dwie nóżki i wtedy sam dajesz pull-up.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie płytki |
| DO | napis S albo DO | stan styku |
| GND | napis − albo GND | masa |

## Zasada działania, krok po kroku

1. W spoczynku styki w rurce są rozwarte.
2. Pole magnesu ściąga je do siebie i obwód się zamyka.
3. Moduł przenosi to na pin cyfrowy. Na gołej rurce zwierasz pin do masy i czytasz `INPUT_PULLUP`.

## Schemat podłączenia

![Uno: D2 do kontaktronu](../images/reed-switch-mini-wiring.svg)

DO do D2. Magnes prowadzisz wzdłuż rurki, niekoniecznie w jej czoło.

| Arduino Uno | Mini kontaktron | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | DO | stan styku |

Okablowanie i schemat ideowy: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).

## Przykładowy kod

Interfejs to GPIO. Biblioteka nie jest potrzebna. Styk drga, więc krótki filtr w szkicu jest na miejscu.

```cpp
constexpr uint8_t PIN_DO = 2;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
}

void loop() {
  Serial.println(digitalRead(PIN_DO) == LOW ? "magnet" : "open");
  delay(20);
}
```

`magnet` oznacza LOW na D2. Jeśli opis na twojej płytce jest odwrotny, zamień napisy w kodzie, nie okablowanie.

## Ograniczenia i problemy

- Rurka pęka przy zgięciu nóżek tuż przy szkle.
- Styk nie lubi prądu cewki ani żarówki. Zostaw go przy GPIO.
- Drgania styku dają kilka zboczy na jedno zbliżenie.

## Zastosowania

- Czujnik otwarcia drzwi.
- Krańcówka pokrywy bez Halla.

## Źródła

- Lekcja w tym repozytorium: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).
