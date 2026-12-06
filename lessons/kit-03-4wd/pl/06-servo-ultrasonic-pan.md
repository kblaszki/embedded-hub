# Lekcja 06 — Głowica skanująca

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/06-servo-ultrasonic-pan.md)

## Cel

Podłączyć SG90 na `D9`, ustawić 90° i dopiero wtedy przykręcić orczyk z czujnikiem na wprost. Zakres roboczy to 60°–120°, nie dobijanie do zderzaka.

## Kryteria sukcesu

- [ ] Po wgraniu, zanim dotkniesz orczyka, dźwignia serwa stoi i nie brzęczy.
- [ ] Orczyk przykręcony w tej pozycji patrzy czujnikiem do przodu.
- [ ] Szkic wodzi czujnik między 60° a 120°, a Serial pokazuje centymetry.
- [ ] Uno nie resetuje się przy ruchu. Jeśli się resetuje, zatrzymujesz próbę.

## Części

| Ilość | Część | id |
| --- | --- | --- |
| 1 | Serwo SG90 | `servo-sg90` |
| 1 | HC-SR04 już sprawdzony | `ultrasonic-hcsr04` |
| 1 | Uchwyt głowicy | `mounting-bracket-set-4wd` |

Notatka: [SG90](../../../inventory/notes/pl/servo-sg90.md). Wzór impulsu: `us = 1000 + angle * 1000 / 180`. Środek to około 1500 µs. Biblioteka `Servo` liczy to za ciebie.

## Specyfikacja techniczna

| Przewód | Nakładka `D9` |
| --- | --- |
| brązowy albo czarny | `G` |
| czerwony | `V` |
| pomarańczowy albo żółty | `S` |

Prąd serwa idzie z `V`, czyli z 5 V Uno przez USB. Jeden lekki SG90 na biurku zwykle to unosi. Skok przy zderzaku albo przy trzymanym orczyku resetuje Uno. To nie jest powód, żeby wlać 6 V z koszyka w `V`.

`Servo.h` zajmuje Timer1. PWM na `D9` i `D10` wtedy nie działa. Koła zostały na `D5` i `D6` właśnie po to. `TRIG` na `D10` dalej jest zwykłym `digitalWrite`.

## Budowa i pinout

![Brązowy, czerwony, pomarańczowy](../../../inventory/notes/images/servo-sg90-pinout.svg)

Kolory taniego serwa bywają inne. Sygnał jest tym przewodem, który idzie na `S`, nie na `V`.

## Zasada działania, krok po kroku

1. USB i koszyk wyłączone. Wtyczka serwa na `D9`, kolory jak w tabeli. Orczyka jeszcze nie ma.
2. Wgraj szkic. Zostaw go w `setup`, czyli na 90°. Serwo podjedzie i stanie.
3. Teraz nałóż orczyk tak, aby ramię pod czujnik było na wprost, i przykręć małą śrubkę.
4. Czujnik z lekcji 05 przekładasz z sztywnego uchwytu na to ramię. Przewody mają luźną pętlę. Przy 60° i przy 120° nie są napięte.
5. Dopiero teraz puszczasz pętlę. Patrz, czy obudowa nie dobija do śruby pokładu. Jeśli brzęczy na końcu, zawęź kąty, nie dociskaj.

## Schemat podłączenia

![SG90 na D9, czujnik zostaje na D10 i D11](../images/06-servo-pan-wiring.svg)

| SG90 | `D9` |
| --- | --- |
| GND | `G` |
| +5V | `V` |
| SIG | `S` |

Silniki, `ENA`, `ENB` i HC-SR04 bez zmian.

## Przykładowy kod

```cpp
#include <Servo.h>

const int SERVO_PIN = 9;
const int TRIG_PIN = 10;
const int ECHO_PIN = 11;
Servo head;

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
  head.attach(SERVO_PIN);
  head.write(90);
  delay(500);
  Serial.println("horn on now, sensor forward");
  delay(4000);
}

void loop() {
  for (int angle = 60; angle <= 120; angle += 30) {
    head.write(angle);
    delay(250);
    Serial.print(angle);
    Serial.print(" ");
    Serial.println(readCm());
    delay(60);
  }
}
```

Cztery sekundy po starcie są po to, żebyś przykręcił orczyk przy 90°. Przy następnych wgraniach orczyk już jest. Nie wołaj `write(0)` ani `write(180)`, jeśli słyszysz stuk zderzaka.

## Co może uszkodzić sprzęt

- Orczyk przykręcony przed centrowaniem, a potem `write(90)`, które jedzie pod prąd w śrubę. Trybiki SG90 są plastikowe i ścinają się.
- Koszyk 6 V na `V` nakładki, „bo serwo resetuje Uno”. To pali szynę 5 V. Reset znaczy: lżejszy ruch, krótszy kąt, albo koniec próby. Nie nowe napięcie.
- Przewód czujnika naciągnięty na skrajnym kącie. Zrywa pin HC-SR04.
- `tone()` razem z `Servo.h` na Uno. Ten kurs nie używa `tone()`.
- Serwo na `D5`. Zginęłaby prędkość kół i zostałby konflikt timera.

## Weryfikacja

- [ ] Przy 90° czujnik patrzy w przód auta.
- [ ] 60°, 90° i 120° dają trzy różne odczyty, gdy dłoń jest z jednej strony.
- [ ] Uno nie gaśnie w trakcie skanu.

## Dalej

[Lekcja 07 — Omijanie](07-obstacle-avoidance.md)
