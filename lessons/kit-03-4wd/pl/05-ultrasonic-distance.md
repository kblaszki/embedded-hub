# Lekcja 05 — Odległość, jeszcze bez skrętu

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/05-ultrasonic-distance.md)

## Cel

Zamocować HC-SR04 na przednim uchwycie, na sztywno, i czytać centymetry. Koła zostają podłączone, ale ten szkic ich nie rusza. Serwo przychodzi w następnej lekcji, po wycentrowaniu.

## Kryteria sukcesu

- [ ] Dłoń w 20 cm daje odczyt w okolicy 20, nie zero i nie 400.
- [ ] Brak echa drukuje `no echo`, nie `0 cm`.
- [ ] Między pomiarami jest co najmniej 60 ms.
- [ ] Czujnik patrzy do przodu, kilka centymetrów nad podłogą, nie w dół w blat.

## Części

| Ilość | Część | id |
| --- | --- | --- |
| 1 | HC-SR04 | `ultrasonic-hcsr04` |
| 1 | Uchwyt z zestawu | `mounting-bracket-set-4wd` |
| 1 | Robot po lekcji 04 | `sensor-shield-v5`, `arduino-uno-r3` |

Notatka: [HC-SR04](../../../inventory/notes/pl/ultrasonic-hcsr04.md).

## Podstawowe informacje

Moduł nie podaje centymetrów. Wysyła paczkę 40 kHz i trzyma `ECHO` w HIGH przez czas lotu tam i z powrotem. Na Uno `ECHO` jest 5 V i wchodzi wprost w pin. Wzór tego kursu to `cm = us / 58.2`.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Zasilanie | 5 V z `V`, nie z GPIO |
| `TRIG` | `D10` `S`, impuls HIGH około 10 µs |
| `ECHO` | `D11` `S` |
| Zakres | około 2–400 cm |
| Przerwa | co najmniej 60 ms |
| Timeout | 30000 µs. Bez niego `pulseIn` czeka sekundę |

## Budowa i pinout

![VCC, TRIG, ECHO, GND](../../../inventory/notes/images/ultrasonic-hcsr04-pinout.svg)

![Impuls TRIG i czas ECHO](../../../inventory/notes/images/ultrasonic-hcsr04-timing.svg)

Gdy przetworniki są do ciebie, a piny w dół, od lewej jest VCC, TRIG, ECHO, GND. Zamiana TRIG z ECHO daje zera.

## Zasada działania, krok po kroku

1. Przykręć czujnik do przedniego uchwytu. Oczy na wprost, nie w podłogę.
2. Koszyk i USB wyłączone.
3. Na złączu `D10`: `G` do GND czujnika, `V` do VCC, `S` do TRIG.
4. `D11` `S` do ECHO. `V` i `G` przy `D11` zostają puste. Czujnik ma jedną masę i jedno 5 V.
5. Wgraj szkic. Koszyk może zostać wyłączony: ten program nie jedzie. USB wystarczy.
6. Linijką sprawdź 10 cm, 20 cm i 40 cm od czoła przetworników. Miękka tkanina i ściana pod skosem nie oddają echa. To nie jest zła masa.

## Schemat podłączenia

![D10 zasila i wyzwala, D11 słucha ECHO](../images/05-ultrasonic-wiring.svg)

Reszta robota zostaje jak w lekcji 04. Nowy jest tylko czujnik.

| Nakładka | HC-SR04 |
| --- | --- |
| `D10` `V` | VCC |
| `D10` `G` | GND |
| `D10` `S` | TRIG |
| `D11` `S` | ECHO |

## Przykładowy kod

```cpp
const int TRIG_PIN = 10;
const int ECHO_PIN = 11;

float readCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (us == 0) return -1.0f;
  return us / 58.2f;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  float cm = readCm();
  if (cm < 0) Serial.println("no echo");
  else Serial.println(cm);
  delay(60);
}
```

## Co może uszkodzić sprzęt

- `ECHO` zasilane „na próbę” z pinu, który jest wyjściem HIGH na stałe. `TRIG` jest wyjściem tylko na 10 µs. VCC idzie na `V`.
- Czujnik patrzący w podłogę i przykręcony tak, że przetwornik szoruje. Obudowa pęka, a odczyt i tak jest zły.
- Drugi sonar obok, w tym samym tempie. Echa się mieszają. W tym robocie jest jeden.
- Jazda tym szkicem nie grozi, bo nie rusza mostka. Nie dokładaj `drive()` z lekcji 04, dopóki nie ma progu zatrzymania z lekcji 07.

## Weryfikacja

- [ ] 20 cm linijką daje odczyt bliski 20.
- [ ] Zasłona albo pusta przestrzeń daje `no echo`.
- [ ] Piny silników z lekcji 04 nadal siedzą tam, gdzie siedziały.

## Dalej

[Lekcja 06 — Głowica](06-servo-ultrasonic-pan.md)
