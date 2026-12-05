# Moduł buzzera

## Podstawowe informacje

- Nazwa: płytka buzzera z zestawu Uno.
- Model: moduł, który może być aktywny albo pasywny. Zestaw tego nie rozstrzyga na naklejce.
- Typ: aktuator.
- Zastosowanie: alarm albo nuta, zależnie od tego, co siedzi na płytce.
- Zasada działania: najpierw próbujesz stałego HIGH. Pisk oznacza buzzer aktywny. Cisza, a nuta przy `tone()`, oznacza pasywny. Dopiero wtedy zostawiasz jeden sposób sterowania.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| Piny | zwykle S, VCC, GND |
| Test | HIGH = pisk, to aktywny. `tone` = nuta, to pasywny |

## Budowa i pinout

![Moduł buzzera: VCC, GND, S](../images/buzzer-module-pinout.svg)

Trzy piny z napisami. S to sygnał. Nie zakładaj typu, zanim nie zrobisz próby z noty.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | 5 V |
| GND | napis GND | masa |
| S | napis S albo I/O | sygnał z D8 |

## Zasada działania, krok po kroku

1. Podajesz HIGH na S na ćwierć sekundy.
2. Pisk oznacza generator w środku.
3. Brak pisku i czysty ton przy `tone(8, 440, 200)` oznacza przetwornik pasywny.

## Schemat podłączenia

![Uno: D8 do S](../images/buzzer-module-wiring.svg)

VCC, GND i S na D8.

| Arduino Uno | Moduł buzzera | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | masa |
| D8 | S | sygnał |

Okablowanie i schemat ideowy: [lekcja 14](/pl/components/14-buzzers-active-and-passive/).

## Przykładowy kod

Najpierw próba DC. Potem, gdy milczy, odkomentuj `tone` w swojej kopii. Tu jest sama próba DC.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(250);
  digitalWrite(8, LOW);
  delay(750);
}
```

Pisk co sekundę: traktuj moduł jak `buzzer-active`. Cisza: wgraj szkic z `buzzer-passive-small`. Charczenie przy obu próbach: zły pin S albo brak masy.

## Ograniczenia i problemy

- Jedna nazwa w pudełku obejmuje dwa różne sterowania.
- Active-LOW na S piszczy, gdy pin jest w stanie niskim albo jako wejście po resecie.

## Zastosowania

- Ten sam alarm co osobne buzzery, po rozpoznaniu typu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 14](/pl/components/14-buzzers-active-and-passive/).
