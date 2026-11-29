# Lekcja 07 — Autonomiczne omijanie przeszkód

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/07-obstacle-avoidance.md)

## Cel

Połączyć wszystko, co zbudowałeś w Lekcjach 01–06 — napęd 4WD z PWM (`D5`/`D6` + `D4/D7/D8/D12`), sonar HC-SR04 (`D10`/`D11`) oraz ruchomą głowicę na serwie SG90 (`D9`) — w kompletnego, autonomicznego robota omijającego przeszkody z czystą maszyną stanów i ucieczką ze ślepego zaułka.

## Kryteria sukcesu

- [ ] Rozumiesz maszynę stanów **Zbieraj dane → Decyduj → Działaj** oraz dlaczego głowica skanuje **wyłącznie po zatrzymaniu**.
- [ ] Regulacja prędkości PWM silników (`D5`/`D6`) i `Servo.h` (`D9`) działają jednocześnie bez żadnego konfliktu Timer1!
- [ ] Auto jedzie z kontrolowaną prędkością, hamuje przed pudełkiem lub ścianą, rozgląda się w lewo i w prawo, skręca w stronę większej przestrzeni oraz wycofuje się ze ślepego zaułka.

## Części

Kompletny pojazd złożony w Lekcjach 01–06:
- `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, 4× `gear-motor-tt`, 4× `tire-tt`, `chassis-acrylic-4wd`, `ultrasonic-hcsr04`, `servo-sg90`, `mounting-bracket-set-4wd`, `battery-holder-4aa`, `jumper-wires`.
- Zalecane do jazdy po podłodze bez USB: `battery-snap-9v` + bateria 9 V w gnieździe DC Uno (dzięki temu skoki prądu silników na koszyku 4×AA nie zresetują Uno ani SG90!).

## Wymagania wstępne

- [Lekcja 04 — Jazda 4WD i sterowanie prędkością PWM](04-4wd-drive-and-pwm.md)
- [Lekcja 06 — Serwo SG90 i głowica skanująca (pan)](06-servo-ultrasonic-pan.md)

## Jak działa algorytm omijania przeszkód

![Tryby autonomiczne: omijanie przeszkód i śledzenie linii](../images/kit-03-4wd-autonomy-scenarios.jpg)

![Geometria skanowania z góry oraz pętla decyzyjna](../images/pl/07-obstacle-avoidance-scan.svg)

### Maszyna stanów (Sense → Decide → Act)

```mermaid
stateDiagram-v2
  [*] --> CRUISE_FWD
  CRUISE_FWD --> BRAKE_AND_BACKUP : frontCm <= STOP_DIST_CM
  CRUISE_FWD --> CRUISE_FWD : frontCm > STOP_DIST_CM
  BRAKE_AND_BACKUP --> SCAN_SIDES : cofanie 180 ms
  SCAN_SIDES --> ESCAPE_180 : leftCm < STOP_DIST_CM && rightCm < STOP_DIST_CM
  SCAN_SIDES --> TURN_LEFT : leftCm >= rightCm
  SCAN_SIDES --> TURN_RIGHT : rightCm > leftCm
  ESCAPE_180 --> CRUISE_FWD : obrót ~180 deg
  TURN_LEFT --> CRUISE_FWD : obrót ~75-90 deg
  TURN_RIGHT --> CRUISE_FWD : obrót ~75-90 deg
```

### Kluczowe decyzje inżynierskie w kodzie
1. **Dlaczego zatrzymujemy się PRZED skanowaniem?** Jazda w trakcie obracania serwa rozmywa wiązkę ultradźwiękową i sprawia, że auto uderzy w ścianę zanim głowica zdąży spojrzeć w bok. Krótkie cofnięcie (180 ms) daje dodatkowo luz przednim narożnikom podczas obrotu!
2. **Dlaczego szybki pojedynczy pomiar w czasie jazdy, ale mediana z 3 przy skanowaniu?** Jadąc prosto chcemy reagować błyskawicznie (~65 ms na cykl), z pojedynczym potwierdzeniem przed hamowaniem. Stojąc w miejscu mamy czas na 3 pomiary z medianą na lewo i prawo, więc pojedyncze fałszywe echo nie skieruje nas w ścianę.
3. **Po co jest ucieczka ze ślepego zaułka?** Bez warunku `leftCm <= STOP_DIST_CM && rightCm <= STOP_DIST_CM` robot w narożniku potrafi kręcić się bez końca w prawo i w lewo. Wycofanie i obrót o ~180° pewnie wyciąga go z pułapki!
4. **Brak konfliktu Timer1 w praktyce:** dzięki naszej mapie pinów (`ENA`/`ENB` na `D5`/`D6` z Timer0, a `Servo` na `D9` z Timer1), `analogWrite(ENA, CRUISE_PWM)` działa perfekcyjnie równolegle z `pan.attach(9)`!

## Kontrola okablowania (bez zmian z Lekcji 04–06)

| Podsystem | Piny na Sensor Shield V5 |
|-----------|--------------------------|
| L298N Lewa (`ENA`, `IN1`, `IN2`) | `D5` (PWM), `D4`, `D7` (rząd `S`) |
| L298N Prawa (`ENB`, `IN3`, `IN4`) | `D6` (PWM), `D8`, `D12` (rząd `S`) |
| Serwo głowicy SG90 | `D9` (`G–V–S`) |
| HC-SR04 (`TRIG`, `ECHO`) | `D10`, `D11` (`G–V–S`) |
| Wspólna masa | L298N `GND` ↔ 4×AA `−` ↔ Shield `G` |

## Schemat ideowy

![Schemat ideowy — Lekcja 07 — Autonomiczne omijanie przeszkód](../images/schematics/pl/07-obstacle-avoidance-schematic.png)

## Kompletny szkic omijania przeszkód

Najpierw przetestuj **na podstawce** (zbliż dłoń przed HC-SR04 i zobacz, jak koła hamują, głowica patrzy w lewo/prawo, a koła kręcą w stronę bardziej wolnej przestrzeni!). Dopiero potem przetestuj na podłodze ze zwykłymi kartonowymi pudełkami.

```cpp
// Lesson 07 - Autonomous 4WD Obstacle Avoidance (PWM + Pan + Dead-End Escape)
// Conflict-free pin map: ENA=5, IN1=4, IN2=7, ENB=6, IN3=8, IN4=12, Servo=9, TRIG=10, ECHO=11
#include <Servo.h>

// --- Motor pins ---
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;

// --- Sensor & servo pins ---
const int SERVO_PIN = 9;
const int TRIG_PIN  = 10;
const int ECHO_PIN  = 11;

// --- Tunable constants for your floor & battery voltage ---
const float LEFT_TRIM   = 1.00;
const float RIGHT_TRIM  = 1.00;
const int   CRUISE_PWM  = 165;  // Smooth indoor cruising speed (0..255)
const int   TURN_PWM    = 210;  // Higher torque for 4WD skid-steer pivot
const int   STOP_DIST_CM = 28;  // Trigger obstacle avoidance at <= 28 cm
const int   TURN_MS     = 420;  // ~75-90 deg turn (tune for your floor!)
const int   UTURN_MS    = 820;  // ~180 deg dead-end escape

const int ANGLE_RIGHT  = 30;
const int ANGLE_CENTER = 90;
const int ANGLE_LEFT   = 150;

Servo pan;

void setMotors(int leftSpeed, int rightSpeed) {
  leftSpeed  = constrain((int)(leftSpeed  * LEFT_TRIM),  -255, 255);
  rightSpeed = constrain((int)(rightSpeed * RIGHT_TRIM), -255, 255);

  if (leftSpeed > 0)       { digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);  analogWrite(ENA, leftSpeed);  }
  else if (leftSpeed < 0)  { digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH); analogWrite(ENA, -leftSpeed); }
  else                     { digitalWrite(IN1, LOW);  digitalWrite(IN2, LOW);  analogWrite(ENA, 255);        }

  if (rightSpeed > 0)      { digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);  analogWrite(ENB, rightSpeed); }
  else if (rightSpeed < 0) { digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH); analogWrite(ENB, -rightSpeed);}
  else                     { digitalWrite(IN3, LOW);  digitalWrite(IN4, LOW);  analogWrite(ENB, 255);        }
}

void stopBrake() { setMotors(0, 0); }

long pingOnceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  return us ? (long)(us / 58UL) : 999;
}

long readDistanceMedianCm() {
  long a = pingOnceCm(); delay(60);
  long b = pingOnceCm(); delay(60);
  long c = pingOnceCm();
  if ((a <= b && b <= c) || (c <= b && b <= a)) return b;
  if ((b <= a && a <= c) || (c <= a && a <= b)) return a;
  return c;
}

long lookAt(int angle) {
  pan.write(angle);
  delay(350);
  return readDistanceMedianCm();
}

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);

  stopBrake();
  pan.attach(SERVO_PIN);
  pan.write(ANGLE_CENTER);
  delay(2500); // Time to set car down safely
}

void loop() {
  long frontCm = pingOnceCm();

  if (frontCm > STOP_DIST_CM) {
    setMotors(CRUISE_PWM, CRUISE_PWM);
    delay(65); // Respect HC-SR04 >= 60 ms ping interval!
    return;
  }

  // Confirm obstacle with one quick double-check to ignore a single stray echo
  delay(60);
  if (pingOnceCm() > STOP_DIST_CM) {
    return;
  }

  // 1. Brake & back up slightly for turn clearance
  stopBrake();
  delay(120);
  setMotors(-CRUISE_PWM, -CRUISE_PWM);
  delay(180);
  stopBrake();
  delay(120);

  // 2. Scan left & right while stationary
  long leftCm  = lookAt(ANGLE_LEFT);
  long rightCm = lookAt(ANGLE_RIGHT);
  pan.write(ANGLE_CENTER);
  delay(250);

  // 3. Decide & execute turn
  if (leftCm <= STOP_DIST_CM && rightCm <= STOP_DIST_CM) {
    // Dead-end: reverse a bit more and do a 180-degree escape
    setMotors(-CRUISE_PWM, -CRUISE_PWM);
    delay(300);
    setMotors(-TURN_PWM, TURN_PWM);
    delay(UTURN_MS);
  } else if (leftCm >= rightCm) {
    setMotors(-TURN_PWM, TURN_PWM); // Pivot Left
    delay(TURN_MS);
  } else {
    setMotors(TURN_PWM, -TURN_PWM); // Pivot Right
    delay(TURN_MS);
  }

  stopBrake();
  delay(150);
}
```

## Strojenie i bezpieczeństwo

- **Jeśli auto dobija do pudełek przed zatrzymaniem:** zwiększ `STOP_DIST_CM` (np. `32–35`) lub zmniejsz `CRUISE_PWM` (np. `145`).
- **Jeśli skręty są za płytkie albo za głębokie:** dostosuj `TURN_MS` (dłuższy czas na dywanie / słabszych bateriach, krótszy na śliskich płytkach / świeżych ogniwach).
- **Jeśli Arduino resetuje się w chwili ruchu serwa po hamowaniu:** przysiadanie napięcia! Zasil Uno z osobnej baterii 9 V na gnieździe DC (albo przejdź do upgrade'u z `buck-mp1584` w Lekcji 09).
- **Uważaj na cienkie nogi krzeseł i skośne meble:** pamiętaj z Lekcji 05 — wąskie nogi (<3 cm) i miękkie zasłony mogą umknąć pojedynczej wiązce ultradźwiękowej!

## Weryfikacja

- [ ] Na podstawce zbliżenie dłoni na <25 cm zatrzymuje koła, głowica skanuje w lewo i prawo, a koła kręcą w stronę wolniejszej strony.
- [ ] Na podłodze z kartonowymi pudełkami pojazd podjeżdża płynnie, hamuje ~25–30 cm przed przeszkodą, skanuje i omija ją.
- [ ] Zablokowany w ślepym zaułku w kształcie litery U (przeszkody z przodu, po lewej i po prawej) cofa się i zawraca o ~180°!

## Dalej

[Lekcja 08 — Śledzenie linii (3× czujnik IR)](08-line-following.md)
