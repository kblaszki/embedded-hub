# Buzzer pasywny

## Podstawowe informacje

- Nazwa: buzzer bez generatora.
- Model: mały przetwornik z zestawu, często bez naklejki z plusem.
- Typ: aktuator.
- Zastosowanie: nuty, melodia, ton o wybranej wysokości.
- Zasada działania: membrana rusza się w takt fali prostokątnej. Samo HIGH daje co najwyżej trzask. Wysokość ustawiasz częstotliwością `tone()`.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V na fali, nie jako stałe zasilanie |
| Prąd | typowo kilkanaście mA |
| Zakres użyteczny | kilkaset herców do kilku kiloherców |
| Sterowanie | `tone(pin, Hz)` i `noTone(pin)` |

## Budowa i pinout

![Buzzer pasywny: sygnał i masa](../images/buzzer-passive-small-pinout.svg)

Dwa piny. Polaryzacja jest słabsza niż w buzzerze aktywnym, ale plus i tak warto trzymać od strony GPIO. Płytka trzy pinowa ma VCC, GND i S.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| S | pin sygnału albo jedna nóżka | fala z GPIO |
| GND | druga nóżka albo GND | masa |
| VCC | tylko płytka 3-pin | 5 V, sygnał osobno na S |

## Zasada działania, krok po kroku

1. `tone` przełącza pin z zadaną częstotliwością.
2. Membrana nadąża i słychać nutę.
3. `noTone` zostawia pin w ciszy.

## Schemat podłączenia

![Uno: D8 do buzzera pasywnego](../images/buzzer-passive-small-wiring.svg)

S na D8. Na Uno `tone` korzysta z Timer2 i wyłącza PWM na D3 i D11 na czas grania.

| Arduino Uno | Buzzer pasywny | Uwagi |
| --- | --- | --- |
| D8 | S | fala |
| GND | GND | masa |

Okablowanie i schemat ideowy: [lekcja 14](/pl/components/14-buzzers-active-and-passive/).

## Przykładowy kod

Bez zewnętrznej biblioteki. `tone` jest w rdzeniu.

```cpp
void setup() {}

void loop() {
  tone(8, 440, 200);
  delay(300);
  noTone(8);
  delay(700);
}
```

Nuta A co sekundę znaczy, że to buzzer pasywny i D8 jest sygnałem. Cisza przy `tone` i pisk przy samym HIGH znaczy, że wpiąłeś buzzer aktywny.

## Ograniczenia i problemy

- Na Uno nie łącz `tone` z PWM na D3 i D11.
- Serwo i `tone` dzielą zasoby timera. Razem się gryzą.
- Częstotliwość poniżej około 100 Hz jest stukaniem, nie tonem.

## Zastosowania

- Prosta melodia.
- Ton, którego wysokość zależy od czujnika.

## Źródła

- Lekcja w tym repozytorium: [lekcja 14](/pl/components/14-buzzers-active-and-passive/).
