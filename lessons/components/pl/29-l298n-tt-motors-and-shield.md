# Lekcja 29 — Sterownik L298N, silniki TT i nakładka Sensor Shield V5

| Pole | Wartość |
|------|---------|
| **Stage** | Motion |
| **Etap (PL)** | Ruch |
| **Status** | Ready |
| **Parts focus** | `l298n-motor-driver`, `gear-motor-tt`, `tire-tt`, `encoder-disc-tt`, `sensor-shield-v5` |

## Podgląd komponentów

| <img src="../../../inventory/images/l298n-motor-driver.jpg" width="110" alt="l298n-motor-driver" /> | <img src="../../../inventory/images/gear-motor-tt.jpg" width="110" alt="gear-motor-tt" /> | <img src="../../../inventory/images/tire-tt.jpg" width="110" alt="tire-tt" /> | <img src="../../../inventory/images/encoder-disc-tt.jpg" width="110" alt="encoder-disc-tt" /> | <img src="../../../inventory/images/sensor-shield-v5.jpg" width="110" alt="sensor-shield-v5" /> |
|:---:|:---:|:---:|:---:|:---:|
| `l298n-motor-driver` | `gear-motor-tt` | `tire-tt` | `encoder-disc-tt` | `sensor-shield-v5` |

## Cel

Zrozumieć, jak dwukanałowy mostek H **`l298n-motor-driver`** steruje zarówno **kierunkiem** (`IN1..IN4`), jak i **prędkością PWM** (`ENA`, `ENB`) żółtych silników z przekładnią `gear-motor-tt`, jak **`encoder-disc-tt`** współpracuje ze szczelinowym `optical-break` (Lekcja 12) do pomiaru drogi, jak nakładka **`sensor-shield-v5`** porządkuje okablowanie `S / V / G` na Arduino Uno oraz uruchomić bezpieczny test na podniesionych kołach według bezkonfliktowej mapy pinów Kit 03.

## Kryteria sukcesu

- [ ] Znasz wszystkie 6 pinów logicznych `l298n-motor-driver` (`ENA`, `IN1`, `IN2`, `IN3`, `IN4`, `ENB`), pamiętasz o zdjęciu zworek `ENA`/`ENB` przed PWM oraz o zworkach zasilania `5V-EN`.
- [ ] **ZAWSZE łączysz masy `GND` baterii, L298N i Arduino Uno**, a podczas testów podnosisz koła nad biurko!
- [ ] Oba kanały płynnie kręcą się do przodu, regulują prędkość PWM, cofają i hamują na bezkonfliktowej mapie Kit 03 (`ENA=D5`, `ENB=D6`, `IN1/2=D4/D7`, `IN3/4=D8/D12`).

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/l298n-motor-driver.jpg" width="48" alt="l298n-motor-driver" /> | 1 | Dwukanałowy sterownik silników L298N | `l298n-motor-driver` |
| <img src="../../../inventory/images/gear-motor-tt.jpg" width="48" alt="gear-motor-tt" /> <img src="../../../inventory/images/tire-tt.jpg" width="48" alt="tire-tt" /> | 2 | Żółte silniki z przekładnią TT + koła z oponami + opcjonalnie tarcze enkodera | `gear-motor-tt`, `tire-tt`, `encoder-disc-tt` |
| <img src="../../../inventory/images/battery-holder-4aa.jpg" width="48" alt="battery-holder-4aa" /> <img src="../../../inventory/images/battery-holder.jpg" width="48" alt="battery-holder" /> | 1 | Pakiet baterii 6–9 V *(4× AA lub 2S Li-ion — nigdy z USB Uno!)* | `battery-holder-4aa` (lub `battery-holder`) |
| <img src="../../../inventory/images/sensor-shield-v5.jpg" width="48" alt="sensor-shield-v5" /> | 1 | *(Opcjonalna nakładka)* Sensor Shield V5 (nakładana na Uno) | `sensor-shield-v5` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Przewody połączeniowe | `jumper-wires` |

## Wymagania wstępne

- [04 — Płytki zasilające i przetwornice buck](04-power-boards-and-buck.md)
- [06 — Tranzystory i silniki DC](06-transistors-and-dc-motors.md)

## Pojęcia

### 1. `l298n-motor-driver` — Podwójny mostek H
- **Dwa kanały:** Kanał A (`OUT1`/`OUT2` ← `ENA`, `IN1`, `IN2`) oraz Kanał B (`OUT3`/`OUT4` ← `ENB`, `IN3`, `IN4`). W pojeździe 4WD lewe silniki łączymy równolegle do `OUT1/2`, a prawe do `OUT3/4`.
- **Tabela kierunków mostka H (Kanał A):**
  - `IN1=HIGH, IN2=LOW` → **Przód**
  - `IN1=LOW, IN2=HIGH` → **Tył**
  - `IN1=LOW, IN2=LOW` → **Wolny wybieg** | `IN1=HIGH, IN2=HIGH` → **Hamulec aktywny**
- **Prędkość PWM (`ENA` / `ENB`):** zdejmij dwie małe czarne zworki z `ENA` i `ENB`, a piny podepnij do sprzętowego PWM **`D5` i `D6`** (zostawiając `D9`/`D10` wolne dla `Servo.h`!).
- **Spadek napięcia ~1,8–2,5 V:** L298N używa tranzystorów bipolarnych, więc przy baterii 6 V na silniki trafia ~4 V — zaczynaj od PWM ≥ `130/255`, aby pokonać opór startowy!
- **Zaciski zasilania (`VMS/+12V`, `GND`, `+5V`):** podaj `6–12 V` na `VMS`. Z założoną zworką **`5V-EN`** (dla `7–12 V`) wbudowany stabilizator 78M05 zasila logikę L298N.

### 2. `gear-motor-tt`, `tire-tt`, `encoder-disc-tt` i `sensor-shield-v5`
- **`gear-motor-tt` + `tire-tt`:** żółta przekładnia 1:48 (~200 RPM @ 6 V, ~150–250 mA pracy, do ~800 mA przy zatrzymaniu). Wsuwaj `tire-tt` ostrożnie na ściętą ośkę, nie wyginając przekładni.
- **`encoder-disc-tt`:** czarna tarcza z 20 szczelinami zakładana na tylną ośkę `gear-motor-tt`. W połączeniu z `optical-break` (Lekcja 12) liczy 20 impulsów/obrót koła do precyzyjnej jazdy prosto!
- **`sensor-shield-v5`:** nakładka na Uno wyprowadzająca dla **każdego pinu** wygodny potrójny zestaw **`S` (Sygnał), `V` (5 V), `G` (GND)** oraz osobne złącza I2C, UART i blok śrubowy zasilania serw (**zdejmij zworkę `SEL`**, gdy podajesz zewnętrzne 5 V na zacisk śrubowy, aby nie cofało prądu do USB Uno!).

## Okablowanie

![Schemat: sterownik L298N z silnikami TT na bezkonfliktowej mapie Kit 03 (D5/D6 PWM, D4/D7/D8/D12)](../images/wiring/29-l298n-tt-motors-and-shield.svg)

| Arduino Uno *(lub `sensor-shield-v5`)* | `l298n-motor-driver` | Funkcja |
|----------------------------------------|----------------------|---------|
| `D5` (`~PWM`) | `ENA` *(zworka ZDJĘTA!)* | Prędkość lewa (`0–255`) |
| `D4` / `D7` | `IN1` / `IN2` | Kierunek lewy |
| `D6` (`~PWM`) | `ENB` *(zworka ZDJĘTA!)* | Prędkość prawa (`0–255`) |
| `D8` / `D12` | `IN3` / `IN4` | Kierunek prawy |
| **`GND`** | **`GND`** + Bateria `−` | **Obowiązkowa wspólna masa!** |
| *(Bateria `+` 6–9 V)* | **`VMS` (`+12V`)** | Zasilanie silników |
| *(Silniki)* | `OUT1/2` = Lewy `gear-motor-tt`, `OUT3/4` = Prawy | Zamień 2 przewody silnika, jeśli kręci się odwrotnie |

## Schemat ideowy

![Schemat ideowy — Lekcja 29 — Sterownik L298N, silniki TT i nakładka Sensor Shield V5](../images/schematics/pl/29-l298n-tt-motors-and-shield.png)

## Minimalny szkic (test na podniesionych kołach — mapa Kit 03)

```cpp
// Lesson 29 - L298N dual TT motor bench test (Kit 03 conflict-free pin map)
// ALWAYS prop wheels off the desk before powering the battery!
constexpr uint8_t ENA = 5;  // PWM Left
constexpr uint8_t IN1 = 4;
constexpr uint8_t IN2 = 7;
constexpr uint8_t ENB = 6;  // PWM Right
constexpr uint8_t IN3 = 8;
constexpr uint8_t IN4 = 12;

void driveMotors(int leftSpeed, int rightSpeed) {
  // Speed range: -255 (full reverse) .. 0 (stop) .. +255 (full forward)
  digitalWrite(IN1, leftSpeed > 0);
  digitalWrite(IN2, leftSpeed < 0);
  analogWrite(ENA, abs(leftSpeed));

  digitalWrite(IN3, rightSpeed > 0);
  digitalWrite(IN4, rightSpeed < 0);
  analogWrite(ENB, abs(rightSpeed));
}

void setup() {
  Serial.begin(9600);
  const uint8_t pins[] = { ENA, IN1, IN2, ENB, IN3, IN4 };
  for (uint8_t p : pins) pinMode(p, OUTPUT);
  driveMotors(0, 0);
  Serial.println("L298N bench test starting in 2 s (keep wheels lifted!)...");
  delay(2000);
}

void loop() {
  Serial.println("Forward (PWM 170)");   driveMotors( 170,  170); delay(1500);
  Serial.println("Stop");                driveMotors(   0,    0); delay(800);
  Serial.println("Reverse (PWM 170)");   driveMotors(-170, -170); delay(1500);
  Serial.println("Spin Right (PWM 170)");driveMotors( 170, -170); delay(1000);
  Serial.println("Stop");                driveMotors(   0,    0); delay(2000);
}
```

## Częste błędy

- **Brak wspólnej masy `GND`** między Uno a L298N: silniki szarpią lub w ogóle nie ruszają!
- **Zostawienie zworek na `ENA`/`ENB`** przy podłączonych `D5`/`D6`: zwiera piny PWM Uno do +5 V — ZAWSZE je zdejmij przed PWM!
- **Silniki buczą i stoją przy `PWM = 80`:** L298N zabiera ~2 V; testuj od `PWM = 160–200` ze świeżymi bateriami.

## Weryfikacja

1. Na podniesionych kołach oba silniki kręcą się do przodu (1,5 s), zatrzymują, cofają (1,5 s) i obracają w miejscu (1 s).
2. Jeśli jedno koło kręci się w złą stronę podczas „Przód”, po prostu zamień miejscami jego dwa przewody w `OUT1/OUT2` (lub `OUT3/OUT4`).

## Dalej

1. [30 — ESP32 DevKit: zasady 3,3 V, mapa GPIO i sterowanie Wi-Fi](30-esp32-devkit-wireless.md) — przejście do 32-bitowego Wi-Fi/BLE!

---

### Zobacz też

Pełny 10-lekcyjny kurs budowy robota na dokładnie tych elementach: [Kit 03 — Robot 4WD (PL)](../../kit-03-4wd/pl/README.md).

---

**Dostępne też:** [English](../en/29-l298n-tt-motors-and-shield.md)
