# Lekcja 28 — Mikroserwo (SG90) i silnik krokowy (28BYJ-48 + ULN2003)

| Pole | Wartość |
|------|---------|
| **Stage** | Motion |
| **Etap (PL)** | Ruch |
| **Status** | Ready |
| **Parts focus** | `servo-sg90`, `stepper-28byj-48`, `uln2003-stepper-driver` |

## Podgląd komponentów

| <img src="../../../inventory/images/servo-sg90.jpg" width="110" alt="servo-sg90" /> | <img src="../../../inventory/images/stepper-28byj-48.jpg" width="110" alt="stepper-28byj-48" /> | <img src="../../../inventory/images/uln2003-stepper-driver.jpg" width="110" alt="uln2003-stepper-driver" /> |
|:---:|:---:|:---:|
| `servo-sg90` | `stepper-28byj-48` | `uln2003-stepper-driver` |

## Cel

Zrozumieć zasadniczą różnicę między **serwomechanizmem z pętlą sprzężenia** (`servo-sg90`, `0–180°` impulsami 50 Hz) a **silnikiem krokowym z przekładnią** (`stepper-28byj-48` + `uln2003-stepper-driver`, ciągłe 360° w dokładnych `2048` krokach/obrót), uniknąć dwóch klasycznych pułapek Uno (`Servo.h` wyłączającego PWM na `D9`/`D10` oraz kolejności pinów `4, 6, 5, 7`!) i uruchomić oba napędy bezpiecznie z zewnętrznego 5 V na Arduino Uno.

## Kryteria sukcesu

- [ ] Podłączasz `servo-sg90` poprawnie (**Brązowy = GND, Czerwony = +5 V, Pomarańczowy = `D9`**), nie kręcisz orczykiem na siłę i trzymasz się bezpiecznego zakresu `20–160°`.
- [ ] Wiesz, dlaczego `Stepper(2048, 4, 6, 5, 7)` zamienia środkowe piny `IN2`/`IN3`, aby `28BYJ-48` obracał się płynnie zamiast tylko brzęczeć!
- [ ] Zasilasz silniki z **zewnętrznego 5 V ze wspólnym `GND`** (np. `breadboard-power` lub `buck-mp1584`), unikając resetów Uno na USB.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/servo-sg90.jpg" width="48" alt="servo-sg90" /> | 1 | Mikroserwo 9 g (`0–180°`) | `servo-sg90` |
| <img src="../../../inventory/images/stepper-28byj-48.jpg" width="48" alt="stepper-28byj-48" /> <img src="../../../inventory/images/uln2003-stepper-driver.jpg" width="48" alt="uln2003-stepper-driver" /> | 1 | Silnik krokowy 5 V z przekładnią + sterownik ULN2003 | `stepper-28byj-48`, `uln2003-stepper-driver` |
| <img src="../../../inventory/images/breadboard-power.jpg" width="48" alt="breadboard-power" /> <img src="../../../inventory/images/buck-mp1584.jpg" width="48" alt="buck-mp1584" /> | 1 | Zewnętrzne zasilanie 5 V *(zalecane dla momentu i stabilności Uno)* | `breadboard-power` lub `buck-mp1584` + `battery-holder-4aa` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [04 — Płytki zasilające i przetwornice buck](04-power-boards-and-buck.md)
- [06 — Tranzystory i silniki DC](06-transistors-and-dc-motors.md)

## Pojęcia

### 1. `servo-sg90` — Precyzyjne pozycjonowanie kątowe (`0–180°`)
Wewnątrz niebieskiej obudowy znajduje się silnik DC, przekładnia, potencjometr położenia i układ regulacji:
- **3 przewody:** **Brązowy = `GND`**, **Czerwony = `+5 V`** (szczyty 400–600 mA!), **Pomarańczowy = Sygnał (`D9`)**.
- **Sterowanie:** impuls 50 Hz (okres `20 ms`), gdzie `1,0 ms` ≈ `0°`, `1,5 ms` ≈ `90°`, `2,0 ms` ≈ `180°`. Wystarczy wbudowane `<Servo.h>` (`servo.write(kąt)`).
- **Skutek uboczny Timer1:** `<Servo.h>` przejmuje na Uno **Timer1**, co wyłącza `analogWrite()` PWM na pinach **`D9` i `D10`**!

### 2. `stepper-28byj-48` + `uln2003-stepper-driver` — Ciągły precyzyjny obrót
5-woltowy unipolarny silnik krokowy z przekładnią ~1:64 (~**2048 pełnych kroków na obrót 360°**):
- **Nigdy nie wpinaj `28BYJ-48` wprost do Arduino!** Biała 5-pinowa wtyczka wchodzi wprost w `uln2003-stepper-driver` (matryca tranzystorów Darlingtona + 4 diody LED `A–D`!).
- **Zasilanie:** dokładnie **5 V** na 2-pinowym złączu `+`/`−` (z założoną zworką obok), ze wspólnym `GND` z Uno!
- **ZASADA KOLEJNOŚCI `4, 6, 5, 7`:** biblioteka `Stepper` wymaga sekwencji cewek `IN1, IN3, IN2, IN4`! Choć łączysz `D4→IN1, D5→IN2, D6→IN3, D7→IN4`, w kodzie MUSISZ wpisać **`Stepper(2048, 4, 6, 5, 7)`** — inaczej ośka tylko wibruje i nie kręci się wstecz!
- **Limit obrotów:** ustawiaj `setSpeed()` w zakresie **`5`–`12` RPM** (powyżej 15 RPM silnik gubi kroki!).

## Okablowanie

![Schemat: serwo SG90 na D9 i silnik krokowy 28BYJ-48 ze sterownikiem ULN2003 na D4..D7 z zewnętrznym 5 V](../images/wiring/28-servo-sg90-and-stepper-28byj48.jpg)

| Arduino Uno | `servo-sg90` | `uln2003-stepper-driver` | Zewnętrzna szyna 5 V |
|-------------|--------------|--------------------------|----------------------|
| `D9` | **Pomarańczowy** (`SIG`) | — | — |
| `D4`, `D5`, `D6`, `D7` | — | `IN1`, `IN2`, `IN3`, `IN4` | — |
| `GND` | **Brązowy** (`GND`) | `−` (`GND`) | **Zewnętrzne `GND`** *(WSZYSTKO razem!)* |
| *(Nie przeciążaj `5V` Uno!)* | **Czerwony** (`+5V`) | `+` (`5V`) | **Zewnętrzne `+5V`** |

## Schemat ideowy

![Schemat ideowy — Lekcja 28 — Mikroserwo (SG90) i silnik krokowy (28BYJ-48 + ULN2003)](../images/schematics/pl/28-servo-sg90-and-stepper-28byj48.png)

## Minimalny szkic (ruch `servo-sg90` + pół obrotu `28BYJ-48` w obie strony)

```cpp
// Lesson 28 - SG90 servo (D9) + 28BYJ-48 stepper on ULN2003 (D4..D7)
#include <Servo.h>
#include <Stepper.h>

constexpr uint8_t SERVO_PIN = 9;
constexpr int STEPS_PER_REV = 2048;

Servo myServo;
// CRITICAL: Middle pins swapped (4, 6, 5, 7 = IN1, IN3, IN2, IN4) for 28BYJ-48!
Stepper myStepper(STEPS_PER_REV, 4, 6, 5, 7);

void releaseStepperCoils() {
  // Turn coils off when idle so 28BYJ-48 stays cool and saves battery!
  for (uint8_t p = 4; p <= 7; p++) digitalWrite(p, LOW);
}

void setup() {
  Serial.begin(9600);
  myServo.attach(SERVO_PIN);
  myServo.write(90);       // Safe center position
  myStepper.setSpeed(10);  // 10 RPM (reliable torque, no skipped steps)
  delay(500);
}

void loop() {
  Serial.println("Servo: 30 -> 150 -> 90 deg");
  myServo.write(30);  delay(600);
  myServo.write(150); delay(600);
  myServo.write(90);  delay(500);

  Serial.println("Stepper: +180 deg CW, then -180 deg CCW");
  myStepper.step(STEPS_PER_REV / 2);
  delay(300);
  myStepper.step(-STEPS_PER_REV / 2);
  releaseStepperCoils();
  delay(1000);
}
```

## Częste błędy

- **Silnik krokowy tylko drży lub kręci się w jedną stronę:** wpisałeś `Stepper(2048, 4, 5, 6, 7)` zamiast **`Stepper(2048, 4, 6, 5, 7)`**!
- **Silnik krokowy parzy podczas postoju:** po `.step()` cewki zostają zasilone — wywołuj `releaseStepperCoils()`, gdy nie potrzebujesz momentu trzymającego!
- **Uno resetuje się przy ruchu serwa:** spadek napięcia USB — przełącz czerwony przewód `+5V` na zewnętrzny zasilacz 5 V ze wspólną masą.

## Weryfikacja

1. `servo-sg90` płynnie przechodzi `30° → 150° → 90°` bez brzęczenia na krańcówkach.
2. Wszystkie 4 czerwone LED (`A, B, C, D`) na `uln2003-stepper-driver` płynnie biegną po kolei, a ośka obraca się dokładnie o pół obrotu w prawo i w lewo!

## Dalej

1. [29 — Sterownik L298N, silniki TT i nakładka Sensor Shield V5](29-l298n-tt-motors-and-shield.md) — dwukanałowy mostek H dużej mocy dla robotów!

---

### Zobacz też

Opcjonalnie: [projects/11-ir-stepper](../../../projects/11-ir-stepper/), [projects/12-rfid-servo](../../../projects/12-rfid-servo/) oraz [Kit 03 Lekcja 06 — Serwo i skanowanie ultradźwiękowe](../../kit-03-4wd/pl/06-servo-ultrasonic-pan.md).

---

**Dostępne też:** [English](../en/28-servo-sg90-and-stepper-28byj48.md)
