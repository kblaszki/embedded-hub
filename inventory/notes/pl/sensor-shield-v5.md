# Sensor Shield V5

## Podstawowe informacje

- Nazwa: nakładka wyprowadzająca piny Uno.
- Model: Sensor Shield V5.
- Typ: nakładka.
- Zastosowanie: wtykanie czujników i serw w złącza G-V-S zamiast w gołe piny.
- Zasada działania: nakładka nie przetwarza sygnałów. Pin D7 na nakładce to ten sam D7 co na Uno. Złącze trzy pinowe przy D7 to masa, 5 V i sygnał, w kolejności nadrukowanej G V S.
- Producent: nakładka z zestawu 4WD, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Zasilanie logiczne | z Uno, 5 V |
| Zacisk zewnętrzny | osobne zasilanie serw albo silników. Nie myl go z pinem 5 V |
| Złącza | G-V-S dla pinów cyfrowych i analogowych |
| Interfejs | brak własnego. To przedłużenie pinów |

## Budowa i pinout

![Sensor Shield: złącza G V S](../images/sensor-shield-v5-pinout.svg)

Nakładasz ją na Uno tak, aby napisy pinów się zgadzały. Każde złącze serwomechanizmu ma trzy piny: G przy krawędzi zwykle masa, potem V, potem S. Sprawdź nadruk na swojej sztuce, bo tanie nakładki bywają opisane odwrotnie. Zły GVS pali serwo albo czujnik.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| G | pierwszy pin złącza, sprawdź nadruk | masa |
| V | środkowy | 5 V z Uno, o ile nie przełączysz zasilania |
| S | sygnał, numer jak na Uno | GPIO albo ADC tego numeru |

## Zasada działania, krok po kroku

1. Szkic dalej używa numerów Uno.
2. Wtyczka czujnika wchodzi w G-V-S tego numeru.
3. Prąd serw i silników bierz z zacisku zewnętrznego, nie z pinu 5 V przez nakładkę.

## Schemat podłączenia

![Serwo w złącze D9 nakładki](../images/sensor-shield-v5-wiring.svg)

Przykład: serwo w złącze D9, brązowy przy G, czerwony przy V, pomarańczowy przy S. Czujnik trzy pinowy analogowy w złącze A0 w tej samej kolejności.

| Arduino Uno | Sensor Shield V5 | Uwagi |
| --- | --- | --- |
| D9 na nakładce | SIG serwa | S |
| 5V na nakładce | +5V serwa | V. Przy obciążeniu osobna szyna |
| GND na nakładce | GND serwa | G |

Okablowanie i schemat ideowy: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).

## Przykładowy kod

Nakładka nie ma adresu ani biblioteki. Kod serwa jest taki sam jak bez niej.

```cpp
#include <Servo.h>

Servo arm;

void setup() {
  arm.attach(9);
  arm.write(90);
}

void loop() {}
```

Serwo jedzie, więc GVS na D9 jest zgodny z nadrukiem. Serwo gorące i martwe: V i G zamienione. Czujnik analogowy na A0 daje te same liczby co bez nakładki.

## Ograniczenia i problemy

- Pin 5 V Uno nadal ma ten sam limit prądu. Nakładka go nie zwiększa.
- Zwarcie V do G na jednym złączu resetuje albo pali ścieżkę.
- Bluetooth i I2C na nakładce to te same piny co na Uno, nie druga magistrala.

## Zastosowania

- Szybkie wpięcie serwa i czujników w robocie 4WD.

## Źródła

- Lekcja w tym repozytorium: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).
