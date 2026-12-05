# Buzzer aktywny

## Podstawowe informacje

- Nazwa: buzzer z własnym generatorem.
- Model: moduł aktywny z zestawu. Na wierzchu często jest naklejka z plusem.
- Typ: aktuator.
- Zastosowanie: jeden stały pisk, alarm.
- Zasada działania: w środku jest generator. Podajesz napięcie stałe i słyszysz jedną wysokość. `tone()` go nie stroi, tylko charczy.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| Prąd | typowo 15–30 mA |
| Dźwięk | jedna częstotliwość, zwykle około 2 kHz |
| Sterowanie | `digitalWrite`. Część płytek 3-pin jest active-LOW |

## Budowa i pinout

![Buzzer aktywny: plus i minus](../images/buzzer-active-pinout.svg)

Dwa piny: plus oznaczony, minus to drugi. Płytka trzy pinowa ma VCC, GND i I/O. Plus jest na naklejce albo przy dłuższej nóżce, gdy buzzer jest goły.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| + | naklejka albo VCC | 5 V albo pin GPIO |
| I/O | tylko płytka 3-pin | włączenie. Sprawdź, czy LOW nie piszczy od razu |
| − | drugi pin albo GND | masa |

## Zasada działania, krok po kroku

1. Napięcie stałe uruchamia generator w środku.
2. Słyszysz jeden ton.
3. Zdjęcie napięcia go gasi.

## Schemat podłączenia

![Uno: D8 do buzzera aktywnego](../images/buzzer-active-wiring.svg)

Dwupinowy: plus do D8, minus do GND. Trzypinowy: VCC do 5 V, GND do masy, I/O do D8.

| Arduino Uno | Buzzer aktywny | Uwagi |
| --- | --- | --- |
| D8 | + albo I/O | sygnał |
| 5V | VCC | tylko płytka 3-pin |
| GND | − | masa |

Okablowanie i schemat ideowy: [lekcja 14](/pl/components/14-buzzers-active-and-passive/).

## Przykładowy kod

Bez biblioteki. Bez `tone()`.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(100);
  digitalWrite(8, LOW);
  delay(400);
}
```

Krótki pisk co pół sekundy znaczy, że plus i GPIO są dobre. Ciągły pisk przy LOW znaczy płytkę active-LOW: zamień HIGH z LOW. Charczenie przy `tone()` znaczy, że to jednak buzzer aktywny.

## Ograniczenia i problemy

- `tone()` nie zmieni wysokości.
- Na Uno `tone()` i tak zajmuje Timer2, nawet jeśli ten buzzer go nie potrzebuje.
- Długi przewód i brak masy wspólnej dają cichy, brudny dźwięk.

## Zastosowania

- Alarm przekroczenia progu.
- Potwierdzenie kliknięcia.

## Źródła

- Lekcja w tym repozytorium: [lekcja 14](/pl/components/14-buzzers-active-and-passive/).
