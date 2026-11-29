# Lekcja 24 — Czujnik ultradźwiękowy HC-SR04 i optyczny czujnik tętna

| Pole | Wartość |
|------|---------|
| **Stage** | Sensors |
| **Etap (PL)** | Czujniki |
| **Status** | Ready |
| **Parts focus** | `ultrasonic-hcsr04`, `pulse-sensor` |

## Podgląd komponentów

| <img src="../../../inventory/images/ultrasonic-hcsr04.jpg" width="110" alt="ultrasonic-hcsr04" /> | <img src="../../../inventory/images/pulse-sensor.jpg" width="110" alt="pulse-sensor" /> |
|:---:|:---:|
| `ultrasonic-hcsr04` | `pulse-sensor` |

## Cel

Mierzyć bezdotykowo odległość (`2–400 cm`) sonarem `ultrasonic-hcsr04` (zawsze z bezpiecznym timeoutem `30000 µs` w `pulseIn`, żeby kod nie zamarzał!) oraz oglądać na żywo optyczną falę tętna PPG z `pulse-sensor` na Arduino Uno i Serial Plotterze.

## Kryteria sukcesu

- [ ] Rozumiesz impuls `10 µs` na `TRIG` i przeliczenie czasu przelotu fali tam i z powrotem `cm = czas_us / 58.2` (z timeoutem `30000 µs`).
- [ ] Pamiętasz o przerwie **≥ 60 ms** między pomiarami (wygaszanie echa) oraz o dzielniku 1 kΩ/2 kΩ na `ECHO` przy podłączaniu HC-SR04 do ESP32 (3,3 V).
- [ ] LED zbliżeniowa na `D8` zapala się, gdy obiekt jest bliżej niż `20 cm`, a `pulse-sensor` na `A0` pokazuje rytmiczne szczyty tętna.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/ultrasonic-hcsr04.jpg" width="48" alt="ultrasonic-hcsr04" /> | 1 | Czujnik ultradźwiękowy (`VCC`, `TRIG`, `ECHO`, `GND`) | `ultrasonic-hcsr04` |
| <img src="../../../inventory/images/pulse-sensor.jpg" width="48" alt="pulse-sensor" /> | 1 | Optyczny czujnik pulsu / tętna PPG (`S`, `+`, `−`) | `pulse-sensor` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Dioda LED 5 mm + rezystor 220 Ω *(wskaźnik zbliżenia)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [02 — Miganie wyjścia cyfrowego](02-digital-output-blink.md)
- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### 1. `ultrasonic-hcsr04` — Sonar 40 kHz (czas przelotu)
- **4 piny:** `VCC` (5 V), `TRIG` (wejście), `ECHO` (wyjście — **impuls 5 V!**), `GND`.
- **Przebieg pomiaru:**
  1. Wyślij czysty impuls **`10 µs` `HIGH`** na `TRIG`.
  2. Moduł wysyła 8 impulsów ultradźwiękowych 40 kHz i trzyma `ECHO` w stanie `HIGH` do powrotu echa.
  3. Zmierz czas trwania `ECHO` w mikrosekundach: `pulseIn(ECHO, HIGH, 30000UL)`.
  4. Dźwięk pokonuje ~`0,0343 cm/µs` **tam i z powrotem** → **`cm = us * 0.0343 / 2.0`** (≈ `us / 58.2`).
- **Dlaczego timeout `30000UL` jest obowiązkowy:** bez niego `pulseIn()` zawiesza pętlę na **1 pełną sekundę**, gdy czujnik patrzy w pustą przestrzeń!
- **Odstęp ≥ 60 ms:** nie pinguj szybciej niż ~15 Hz (`delay(60)`), bo stare echa z pokoju dają fałszywe bliskie odczyty.

### 2. `pulse-sensor` — Optyczny czujnik PPG
Świeci diodą LED w opuszek palca i fotodiodą mierzy minimalne zmiany pochłaniania światła przy każdym skurczu serca:
- **3 piny:** `S` → `A0`, `+` → `5V`, `−` → `GND`.
- **Technika:** przyłóż opuszek palca **bardzo delikatnie** (mocny docisk wypycha krew z naczyń włosowatych i spłaszcza wykres!). Nie ruszaj ręką i otwórz **Narzędzia → Serial Plotter**!

## Okablowanie

![Schemat: czujnik ultradźwiękowy HC-SR04 na D10/D11, pulsometr na A0 i LED zbliżeniowa na D8](../images/wiring/24-ultrasonic-hcsr04-and-pulse.jpg)

| Arduino Uno | Moduł | Uwagi |
|-------------|-------|-------|
| `5V` | `ultrasonic-hcsr04` `VCC` + `pulse-sensor` `+` | Zasilanie 5 V |
| `GND` | `GND` (`−`) obu modułów + katoda LED | Wspólna masa |
| `D10` (`OUTPUT`) | `ultrasonic-hcsr04` `TRIG` | Impuls wyzwalający 10 µs |
| `D11` (`INPUT`) | `ultrasonic-hcsr04` `ECHO` | Impuls powrotny 5 V *(na ESP32 daj dzielnik!)* |
| `A0` (`ADC`) | `pulse-sensor` `S` | Analogowa fala tętna PPG |
| `D8` (`OUTPUT`) | `220 Ω` → anoda LED → `GND` | Świeci, gdy `< 20 cm` |

## Schemat ideowy

![Schemat ideowy — Lekcja 24 — Czujnik ultradźwiękowy HC-SR04 i optyczny czujnik tętna](../images/schematics/pl/24-ultrasonic-hcsr04-and-pulse.png)

## Minimalny szkic (odległość HC-SR04 + LED zbliżeniowa + odczyt PPG)

```cpp
// Lesson 24 - HC-SR04 ultrasonic sonar (D10/D11) + pulse-sensor (A0) + alert LED (D8)
constexpr uint8_t TRIG_PIN  = 10;
constexpr uint8_t ECHO_PIN  = 11;
constexpr uint8_t PULSE_PIN = A0;
constexpr uint8_t LED_PIN   = 8;

// Returns distance in cm, or -1.0 if out of range / timeout
float readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL); // 30 ms timeout (~5 m max)
  if (us == 0) return -1.0f;
  return us / 58.2f;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  float cm = readDistanceCm();
  int ppg  = analogRead(PULSE_PIN);

  bool closeObj = (cm > 0.0f && cm < 20.0f);
  digitalWrite(LED_PIN, closeObj ? HIGH : LOW);

  Serial.print("Dist_cm:"); Serial.print(cm, 1);
  Serial.print(", PPG:");    Serial.println(ppg);
  delay(80); // >= 60 ms echo settle interval
}
```

## Częste błędy

- **Ciągłe odczyty `0.0` lub `-1.0`:** zamienione `TRIG`/`ECHO` albo celowanie w miękką zasłonę/skośną ścianę. Testuj na płaskiej okładce książki!
- **Brak timeoutu `30000UL`:** robot zamarza na sekundę, gdy nie widzi przeszkody.
- **Zbyt mocny ucisk palca na `pulse-sensor`:** tłumi przepływ krwi — lekki, nieruchomy dotyk daje najczystszy wykres!

## Weryfikacja

1. Ustaw płaską książkę `10 cm`, `20 cm` i `30 cm` przed `ultrasonic-hcsr04` → Serial Monitor podaje dokładną odległość (±1 cm), a LED `D8` zapala się poniżej `20 cm`.
2. Delikatnie przyłóż palec do `pulse-sensor` i otwórz **Serial Plotter** → widać rytmiczną falę tętna!

## Dalej

1. [25 — Moduł zegara czasu rzeczywistego (RTC)](25-rtc-clock-module.md) — zegar i kalendarz z podtrzymaniem bateryjnym.

---

### Zobacz też

Opcjonalnie: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/) oraz [Kit 03 Lekcja 05 — Pomiar odległości ultradźwiękami](../../kit-03-4wd/pl/05-ultrasonic-distance.md).

---

**Dostępne też:** [English](../en/24-ultrasonic-hcsr04-and-pulse.md)
