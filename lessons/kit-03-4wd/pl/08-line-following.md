# Lekcja 08 — Śledzenie linii (3× czujnik odbiciowy IR)

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/08-line-following.md)

## Cel

Zrozumieć działanie czujników odbiciowych podczerwieni (`line-tracker-module`, układ TCRT5000 + komparator LM393), zamontować i skalibrować wszystkie trzy moduły na przedniej płytce (`A0`, `A1`, `A2`), a następnie płynnie prowadzić pojazd 4WD po zakrzywionej czarnej taśmie przy użyciu różnicowego PWM i odzyskiwania zgubionej linii.

## Kryteria sukcesu

- [ ] Potrafisz wyjaśnić, jak dioda nadawcza IR, fototranzystor odbiorczy, niebieski potencjometr i komparator LM393 zamieniają odbite światło IR na czysty sygnał cyfrowy `DO`.
- [ ] Skalibrowałeś potencjometry wszystkich 3 modułów na Twojej **rzeczywistej** podłodze i matowej czarnej taśmie, sprawdzając stany `010` / `100` / `001` w Serial Monitorze.
- [ ] Pojazd płynnie pokonuje proste odcinki i zakręty, stosując łagodne łuki PWM (`Soft Left`/`Soft Right`), ostre skręty (`Hard Left`/`Hard Right`) i krótkie odzyskiwanie zgubionej linii.

## Części

| Ilość | Część | `parts.yaml` id | Uwagi |
|-------|-------|-----------------|-------|
| 1 | Jeżdżące auto 4WD (z Lekcji 04+) | `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, `gear-motor-tt`, `battery-holder-4aa` | HC-SR04 i SG90 mogą zostać zamontowane (nieużywane) |
| 3 | Czujnik śledzenia linii IR | `line-tracker-module` | Lewy (`A0`), Środkowy (`A1`), Prawy (`A2`) |
| 1 | Przednia płytka montażowa czujników | `sensor-board-mount-4wd` | Pod przednią krawędzią ~5–12 mm nad podłogą |
| 9 | Przewody żeńsko-żeńskie (F–F) | `jumper-wires` | Po 3 przewody (`VCC`, `GND`, `DO`/`OUT`) na czujnik |
| — | Matowa czarna taśma izolacyjna (~18–25 mm) | *(z domu)* | Naklejona na jasną podłogę lub biały brystol |

## Wymagania wstępne

- [Lekcja 04 — Jazda 4WD i sterowanie prędkością PWM](04-4wd-drive-and-pwm.md)

## Jak działają czujniki śledzenia linii IR

Każdy moduł `line-tracker-module` ma z przodu **głowicę optyczną klasy TCRT5000** (przezroczystą/niebieską **diodę IR** emitującą niewidzialne światło 950 nm + ciemny **fototranzystor** odbierający IR), a na płytce **komparator napięcia LM393** oraz **niebieski potencjometr precyzyjny**:

1. **Nad jasną podłogą:** światło IR mocno się odbija do fototranzystora → fototranzystor przewodzi → napięcie analogowe spada poniżej progu komparatora → komparator przełącza wyjście `DO` (i zwykle zapala **diodę sygnałową LED** na płytce).
2. **Nad matową czarną taśmą:** ciemny kolor pochłania większość podczerwieni → odbicie jest słabe → komparator przerzuca `DO` w przeciwny stan logiczny!
3. **Niebieski potencjometr:** ustawia próg napięcia odniesienia dla komparatora LM393 — obracając nim, dokładnie ustawiasz granicę między „jasną podłogą” a „czarną linią”.

![Fizyka odbicia IR, rozstaw 3 czujników i tabela sterowania](../images/pl/08-ir-line-sensors-logic.svg)

### Parametry elektryczne i wejścia/wyjścia

| Pin | Kierunek | Napięcie | Uwagi |
|-----|----------|----------|-------|
| `VCC` | Wejście zasilania | `3,3 – 5,0 V` (na Uno użyj **5 V**) | ~20 mA na czujnik (~60 mA wszystkie 3). |
| `GND` | Masa | `0 V` | Pin `G` na shieldzie. |
| `DO` (lub `OUT` / `S`) | Wyjście cyfrowe (do Uno) | `0 V` lub `5 V` | Czysty stan `HIGH`/`LOW` z komparatora LM393. **Polaryzacja zależy od klona — sprawdź w Serial!** |
| `AO` *(jeśli jest)* | Wyjście analogowe | `0 – 5 V` ciągłe | Opcjonalny surowy poziom odbicia (`analogRead(A0)` = `0..1023`). |

## Geometria montażu i okablowanie

1. Przykręć trzy moduły `line-tracker-module` skierowane **pionowo w dół** do płytki `sensor-board-mount-4wd` pod przednią krawędzią dolnego pokładu.
2. **Wysokość nad podłogą:** celuj w **5–12 mm** (powyżej 20 mm gubią sygnał; poniżej 3 mm haczą o nierówności).
3. **Rozstaw poziomy:** ustaw **Środkowy** czujnik dokładnie nad środkiem czarnej taśmy (~20 mm szerokości), a **Lewy** i **Prawy** tuż poza jej krawędziami (~22–28 mm rozstawu między środkami czujników). Gdy auto jedzie prosto po taśmie, czarny kolor widzi wyłącznie środek (`0 1 0`)!

| Moduł IR | Pin modułu | Kolumna Sensor Shield V5 | Rząd |
|----------|------------|--------------------------|------|
| **Lewy** | `VCC` / `GND` / `DO` (`OUT`) | **`A0`** | `V` / `G` / `S` |
| **Środkowy** | `VCC` / `GND` / `DO` (`OUT`) | **`A1`** | `V` / `G` / `S` |
| **Prawy** | `VCC` / `GND` / `DO` (`OUT`) | **`A2`** | `V` / `G` / `S` |

## Przepływ sygnałów

```mermaid
flowchart LR
  L["IR Lewy (A0)"] --> UNO["Arduino Uno + Shield V5"]
  C["IR Środkowy (A1)"] --> UNO
  R["IR Prawy (A2)"] --> UNO
  UNO -->|"ENA (D5) + IN1/IN2"| L298["Mostek H L298N"]
  UNO -->|"ENB (D6) + IN3/IN4"| L298
  L298 --> MOT["4x Silniki TT (Różnicowe łuki)"]
```

## Schemat ideowy

![Schemat ideowy — Lekcja 08 — Śledzenie linii (3× czujnik odbiciowy IR)](../images/schematics/pl/08-line-following-schematic.png)

## Krok 1: Kalibracja PRZED włączeniem silników!

Nigdy nie puszczaj nieskalibrowanego line-followera na podłogę — będzie się tylko kręcił w kółko!
1. Zostaw wyłącznik baterii 4×AA w pozycji **OFF** i podepnij USB.
2. Wgraj szkic poniżej z ustawieniem `const bool CALIBRATION_ONLY = true;` i otwórz **Serial Monitor (9600 baud)**.
3. Postaw pojazd na kołach na **jasnej podłodze**, a potem wsuwaj **czarną taśmę** osobno pod Lewy, Środkowy i Prawy czujnik:
   - Małym śrubokrętem pokręć niebieskim potencjometrem na każdym module tak, aby jego dioda sygnałowa wyraźnie **zapalała się** nad jednym podłożem i **gasła** nad drugim!
   - Spójrz na wydruk `RAW (L C R)`: jeśli nad czarną taśmą pokazuje `1` (`HIGH`), zostaw `LINE_IS_HIGH = true;`; jeśli pokazuje `0` (`LOW`), zmień na `LINE_IS_HIGH = false;`.
4. Potwierdź, że `ON_LINE (L C R)` drukuje:
   - `0 0 0` na jasnej podłodze
   - `0 1 0` centralnie na czarnej taśmie
   - `1 0 0` gdy taśma jest pod lewym czujnikiem
   - `0 0 1` gdy taśma jest pod prawym czujnikiem
5. Następnie ustaw `CALIBRATION_ONLY = false;`, wgraj ponownie i przetestuj na torze!

## Kompletny szkic śledzenia linii z PWM i odzyskiwaniem zakrętów

```cpp
// Lesson 08 - 3-Sensor IR Line Following with Smooth PWM & Curve Recovery
// Conflict-free pin map: ENA=5, IN1=4, IN2=7, ENB=6, IN3=8, IN4=12, IR L/C/R = A0/A1/A2

// --- Step 1: Set true to calibrate pots safely via Serial, then false to drive! ---
const bool CALIBRATION_ONLY = false;

// --- Flip this if your clone module outputs LOW on black tape ---
const bool LINE_IS_HIGH = true;

// --- Motor pins ---
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;

// --- IR sensor pins (used as digital inputs) ---
const int IR_L = A0;
const int IR_C = A1;
const int IR_R = A2;

// --- Speed tuning (keep moderate so the car never overshoots curves!) ---
const float LEFT_TRIM  = 1.00;
const float RIGHT_TRIM = 1.00;
const int   BASE_PWM   = 155;  // Straight speed on black line
const int   SOFT_OUTER = 165;  // Outer wheel during gentle curve
const int   SOFT_INNER = 85;   // Inner wheel during gentle curve
const int   HARD_FWD   = 175;  // Outer wheel during sharp curve
const int   HARD_REV   = -135; // Inner wheel counter-rotation on sharp curve

// Remembers which side last saw the line (-1 = Left, +1 = Right, 0 = none)
int lastSeenDir = 0;
unsigned long lostLineSince = 0;
const unsigned long MAX_SEARCH_MS = 700; // Stop safely if line stays lost > 700 ms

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

bool onLine(int pin) {
  int raw = digitalRead(pin);
  return LINE_IS_HIGH ? (raw == HIGH) : (raw == LOW);
}

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(IR_L, INPUT); pinMode(IR_C, INPUT); pinMode(IR_R, INPUT);
  stopBrake();

  if (!CALIBRATION_ONLY) {
    delay(2000); // Time to align car onto the line
  }
}

void loop() {
  bool L = onLine(IR_L);
  bool C = onLine(IR_C);
  bool R = onLine(IR_R);

  if (CALIBRATION_ONLY) {
    Serial.print("RAW: ");
    Serial.print(digitalRead(IR_L)); Serial.print(" ");
    Serial.print(digitalRead(IR_C)); Serial.print(" ");
    Serial.print(digitalRead(IR_R));
    Serial.print("  |  ON_LINE: ");
    Serial.print(L); Serial.print(C); Serial.println(R);
    delay(150);
    return;
  }

  // Update last known direction whenever an edge sensor triggers
  if (L && !R) lastSeenDir = -1;
  if (R && !L) lastSeenDir = +1;

  if (L || C || R) {
    lostLineSince = 0; // Reset lost-line watchdog
  }

  // 3-sensor steering truth table
  if (!L && C && !R) {
    // 0 1 0 -> Centered on line
    setMotors(BASE_PWM, BASE_PWM);
  } else if (L && C && !R) {
    // 1 1 0 -> Slight drift right -> soft arc left
    setMotors(SOFT_INNER, SOFT_OUTER);
  } else if (L && !C && !R) {
    // 1 0 0 -> Sharp left curve -> pivot left
    setMotors(HARD_REV, HARD_FWD);
  } else if (!L && C && R) {
    // 0 1 1 -> Slight drift left -> soft arc right
    setMotors(SOFT_OUTER, SOFT_INNER);
  } else if (!L && !C && R) {
    // 0 0 1 -> Sharp right curve -> pivot right
    setMotors(HARD_FWD, HARD_REV);
  } else if (L && C && R) {
    // 1 1 1 -> Crossroad or car lifted off floor -> creep slowly (or stopBrake)
    setMotors(BASE_PWM - 20, BASE_PWM - 20);
  } else {
    // 0 0 0 -> Line briefly lost on tight turn -> search in lastSeenDir up to MAX_SEARCH_MS
    if (lostLineSince == 0) {
      lostLineSince = millis();
    }
    if (millis() - lostLineSince < MAX_SEARCH_MS && lastSeenDir != 0) {
      if (lastSeenDir < 0) setMotors(HARD_REV, HARD_FWD);
      else                 setMotors(HARD_FWD, HARD_REV);
    } else {
      stopBrake(); // Truly off track -> stop safely!
    }
  }

  delay(10); // Fast 100 Hz control loop!
}
```

## Na co uważać (pułapki czujników podczerwieni)

1. **Bezpośrednie słońce oślepia czujniki IR:** promienie słoneczne zawierają ogromne ilości podczerwieni 950 nm i zalewają fototranzystory. Testuj w pomieszczeniu z dala od plam ostrego słońca!
2. **Błyszcząca vs matowa czarna taśma:** połyskliwa taśma PCV potrafi odbijać podczerwień niemal jak lustro! Jeśli czujnik nie widzi różnicy, użyj **matowej czarnej taśmy izolacyjnej** albo wydrukuj matową linię na białym papierze.
3. **Przestrzeliwanie zakrętów:** jeśli pojazd wyjeżdża prosto poza łuk, zmniejsz `BASE_PWM` (np. `135–145`) i ułóż łagodniejsze łuki (minimalny promień skrętu ok. 25 cm dla 4WD).
4. **Dlaczego `delay(10)` a nie `delay(200)`?** Przy `200 ms` auto przejeżdża 6–10 cm „na ślepo” między odczytami — potrafi przeskoczyć całą taśmę 2 cm! Pętla 10 ms (100 Hz) daje błyskawiczną reakcję.

## Weryfikacja

- [ ] W trybie `CALIBRATION_ONLY = true` Serial pewnie pokazuje `000` na podłodze, `010` na środku, `100` z lewej, `001` z prawej.
- [ ] Podczas jazdy pojazd płynnie pokonuje owal lub ósemkę z ~20 mm matowej czarnej taśmy.
- [ ] Podniesienie pojazdu lub zjazd z końca taśmy bezpiecznie zatrzymuje silniki po `700 ms`.

## Dalej

[Lekcja 09 — Rozbudowa i ulepszenia pojazdu](09-upgrades-and-expansions.md)
