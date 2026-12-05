# Sterownik ULN2003

## Podstawowe informacje

- Nazwa: płytka sterownika do silnika krokowego.
- Model: ULN2003, gniazdo pod 28BYJ-48.
- Typ: sterownik.
- Zastosowanie: włączanie cewek silnika z pinów logicznych.
- Zasada działania: każdy kanał ULN2003 to klucz do masy. HIGH na INx włącza odpowiadającą cewkę. Prąd cewki idzie z szyny 5 V, nie z pinu Arduino.
- Producent: płytka z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Zasilanie cewek | 5 V na zacisk albo pin + |
| Wejścia | IN1–IN4, poziom 5 V |
| Dioda na kanale | świeci, gdy dana faza jest włączona |
| Gniazdo | wtyczka 28BYJ-48 |

## Budowa i pinout

![ULN2003: IN1–IN4, plus i minus](../images/uln2003-stepper-driver-pinout.svg)

Z jednej strony cztery piny IN1–IN4. Obok pin zasilania + i −. Z drugiej strony białe gniazdo silnika. Cztery diody pokazują, która faza właśnie pracuje.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| IN1 | pierwszy z czwórki | faza A, z D4 |
| IN2 | drugi | faza B, z D5 |
| IN3 | trzeci | faza C, z D6 |
| IN4 | czwarty | faza D, z D7 |
| + | pin zasilania | 5 V cewek |
| − | pin masy | masa wspólna z Uno |

## Zasada działania, krok po kroku

1. HIGH na IN ściąga odpowiadającą cewkę do masy.
2. Dioda przy tym IN się zapala.
3. Kolejność IN1, IN3, IN2, IN4, albo para sąsiednich, przesuwa wirnik. Biblioteka zna tę sekwencję, gdy piny podasz w kolejności 4, 6, 5, 7.

## Schemat podłączenia

![Uno: D4–D7 do IN1–IN4](../images/uln2003-stepper-driver-wiring.svg)

Zasilanie 5 V może być z pinu 5 V przy jednym silniku na biurku. Przy dłuższym biegu lepiej wziąć je z szyny, która nie resetuje USB. Masa zawsze wspólna.

| Arduino Uno | Sterownik ULN2003 | Uwagi |
| --- | --- | --- |
| D4 | IN1 | faza |
| D5 | IN2 | faza |
| D6 | IN3 | faza |
| D7 | IN4 | faza |
| 5V | + | cewki |
| GND | − | wspólna masa |

Okablowanie i schemat ideowy: [lekcja 28](/pl/components/28-servo-sg90-and-stepper-28byj48/).

## Przykładowy kod

Kod jest w nocie `stepper-28byj-48`. Tu widać tylko, że samo HIGH na IN1 zapala jedną diodę i jedną cewkę.

```cpp
void setup() {
  for (uint8_t pin = 4; pin <= 7; pin++) pinMode(pin, OUTPUT);
  digitalWrite(4, HIGH);
}

void loop() {}
```

Jedna dioda na płytce znaczy, że IN1 i zasilanie są dobre. Cztery diody naraz grzeją silnik bez powodu. Żadna dioda to brak masy albo sygnał na złym IN.

## Ograniczenia i problemy

- ULN2003 nie jest mostkiem H. Nie napędzisz nim silnika DC w dwie strony bez innego układu.
- Wejście zostawione w powietrzu potrafi zapalić diodę od dotknięcia palcem.

## Zastosowania

- Jedyny przewidywalny sposób na `stepper-28byj-48` z tego zestawu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 28](/pl/components/28-servo-sg90-and-stepper-28byj48/).
