# Lekcja 07 — Omijanie przeszkód

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/07-obstacle-avoidance.md)

## Cel

Złożyć jazdę z lekcji 04 i głowicę z lekcji 06 w jedną pętlę: jedź, a gdy przód ma mniej niż 25 cm, stań, spójrz w lewo i w prawo, skręć w stronę większego odczytu. Okablowanie się nie zmienia.

## Kryteria sukcesu

- [ ] W powietrzu dłoń przed czujnikiem zatrzymuje koła, głowa patrzy w boki, koła kręcą się w stronę ręki, której nie ma.
- [ ] Na podłodze karton zatrzymuje auto, zanim w niego wjedzie.
- [ ] Gdy obie strony są bliskie, auto kręci się w miejscu, a nie pcha w ścianę.
- [ ] Wyłącznik koszyka jest w zasięgu ręki przez pierwszy przejazd.

## Części

Robot z lekcji 06. Nowe części nie dochodzą: `gear-motor-tt`, `l298n-motor-driver`, `servo-sg90`, `ultrasonic-hcsr04`, `sensor-shield-v5`, `battery-holder-4aa`.

## Podstawowe informacje

Pętla jest krótka. Zmierz przód przy 90°. Daleko: jedź. Blisko: stań, zmierz 60° i 120°, skręć w większą liczbę przez pół sekundy, wróć głową na 90°. Brak echa traktuj jak dużą odległość, nie jak zero. Zero kazało by skręcać w pustkę albo w ścianę, zależnie od znaku.

## Specyfikacja techniczna

| Próg | Start | Po co |
| --- | --- | --- |
| zatrzymanie | 25 cm | karton, nie firanka |
| skręt | 500 ms przy `CRUISE` | za krótko nie schodzi z linii ściany |
| skan | 60° i 120° | 0° i 180° dobijają do zderzaka serwa |

`LEFT_TRIM` i `RIGHT_TRIM` skopiuj z lekcji 04. Tu ich nie zgadujesz od nowa.

## Budowa i pinout

Nic nowego. Rysunek z lekcji 06 jest rysunkiem tego robota.

![To samo okablowanie co w lekcji 06](../images/06-servo-pan-wiring.svg)

## Zasada działania, krok po kroku

1. Koła w powietrzu. USB, potem koszyk.
2. Dłoń na wprost zatrzymuje koła. Dłoń z lewej przy skanie ma posłać skręt w prawo.
3. Zdejmij z pudełka. Jeden karton na pustej podłodze. Ręka na wyłączniku.
4. Jeśli auto staje za późno, podnieś próg do 35. Jeśli kręci się w kółko na środku pokoju, opuść próg albo wydłuż skręt. Nie podnoś `CRUISE` jako pierwszej poprawki.
5. Miękka zasłona daje `no echo` i auto jedzie. To limit czujnika, nie błąd masy.

## Schemat podłączenia

| Funkcja | Pin |
| --- | --- |
| koła | jak w lekcji 04 |
| serwo | `D9` |
| TRIG / ECHO | `D10` / `D11` |

## Przykładowy kod

```cpp
#include <Servo.h>

const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;
const int SERVO_PIN = 9, TRIG_PIN = 10, ECHO_PIN = 11;
const int CRUISE = 165;
const float STOP_CM = 25.0f;
float LEFT_TRIM = 1.00f;
float RIGHT_TRIM = 1.00f;
Servo head;

void drive(int left, int right) {
  left = constrain((int)(left * LEFT_TRIM), -255, 255);
  right = constrain((int)(right * RIGHT_TRIM), -255, 255);
  digitalWrite(IN1, left >= 0 ? HIGH : LOW);
  digitalWrite(IN2, left >= 0 ? LOW : HIGH);
  digitalWrite(IN3, right >= 0 ? HIGH : LOW);
  digitalWrite(IN4, right >= 0 ? LOW : HIGH);
  analogWrite(ENA, abs(left));
  analogWrite(ENB, abs(right));
}

float readCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (us == 0) return 400.0f;
  return us / 58.2f;
}

float look(int angle) {
  head.write(angle);
  delay(250);
  float cm = readCm();
  delay(60);
  return cm;
}

void setup() {
  pinMode(ENA, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  head.attach(SERVO_PIN);
  head.write(90);
  drive(0, 0);
  delay(500);
}

void loop() {
  float front = look(90);
  if (front > STOP_CM) {
    drive(CRUISE, CRUISE);
    return;
  }
  drive(0, 0);
  float left = look(60);
  float right = look(120);
  head.write(90);
  if (left < STOP_CM && right < STOP_CM) {
    drive(-CRUISE, CRUISE);
    delay(700);
  } else if (left > right) {
    drive(-CRUISE, CRUISE);
    delay(500);
  } else {
    drive(CRUISE, -CRUISE);
    delay(500);
  }
  drive(0, 0);
}
```

`readCm` zamienia brak echa na 400, czyli „daleko”. W lekcji 05 brak echa był błędem do wypisania. Tu pusty pokój ma znaczyć „jedź”.

## Co może uszkodzić sprzęt

- Pierwszy przejazd na biurku. Ten szkic sam rusza. Pudełko, potem podłoga.
- Podniesienie auta za koło, które właśnie jedzie. Palec w przekładni, a mostek widzi postój i grzeje się.
- Karton przy samym czujniku, bliżej niż 2 cm. HC-SR04 wtedy kłamie i auto nie staje. Próg 25 cm jest powyżej tej martwej strefy, o ile głowa nie jest w kartonie na starcie.
- Dociskanie orczyka, gdy skan „nie patrzy tam, gdzie chcę”. Popraw kąty w kodzie.

## Weryfikacja

- [ ] Dłoń w powietrzu zatrzymuje koła, zanim minie sekunda.
- [ ] Karton na podłodze kończy się skrętem, nie pchnięciem.
- [ ] Po minucie radiator da się dotknąć.

## Dalej

[Lekcja 08 — Linia](08-line-following.md)
