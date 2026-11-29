# Lekcja 05 — Potencjometr jako wejście analogowe (ADC i ściemniacz PWM)

| Pole | Wartość |
|------|---------|
| **Stage** | Inputs |
| **Etap (PL)** | Wejścia |
| **Status** | Ready |
| **Parts focus** | `potentiometer`, `analogRead()`, `analogWrite()` |

## Podgląd komponentów

| <img src="../../../inventory/images/potentiometer.jpg" width="110" alt="potentiometer" /> |
|:---:|
| `potentiometer` |

## Cel

Podłączyć 3-pinowy potencjometr jako regulowany dzielnik napięcia, odczytywać płynne wartości analogowe (`0`–`1023`) na pinie `A0` Arduino Uno i sterować jasnością diody LED przez sprzętowy PWM na `D9`.

## Kryteria sukcesu

- [ ] Rozróżniasz dwa zewnętrzne wyprowadzenia ścieżki oporowej od środkowego ślizgacza (wiper) na `potentiometer`.
- [ ] Wyjaśnisz, jak 10-bitowy przetwornik ADC w Uno zamienia `0–5 V` na liczby `0–1023` (~4,88 mV na krok).
- [ ] Kręcenie gałką płynnie rozjaśnia LED od zera (`0`) do pełnej jasności (`255`), a Serial Monitor drukuje odczyt ADC i napięcie.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Płytka stykowa | `breadboard` |
| <img src="../../../inventory/images/potentiometer.jpg" width="48" alt="potentiometer" /> | 1 | Potencjometr (10 kΩ) | `potentiometer` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> | 1 | LED 5 mm | `led-5mm` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Rezystor 220 Ω | `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | kilka | Przewody | `jumper-wires` |

## Wymagania wstępne

- [02 — Miganie wyjścia cyfrowego](02-digital-output-blink.md)

## Pojęcia

### Jak działa potencjometr
Wewnątrz `potentiometer` znajduje się ścieżka oporowa (zwykle **10 kΩ**) między dwoma zewnętrznymi nóżkami oraz ruchomy ślizgacz (**środkowa nóżka**).
- Podpięcie skrajnych nóżek do `5V` i `GND` tworzy płynny **dzielnik napięcia** (`0,0 V` do `5,0 V` na środku).
- Prąd płynący przez potencjometr 10 kΩ przy 5 V jest minimalny: \( I = 5\text{ V} / 10\,000\ \Omega = 0{,}5\text{ mA} \).
- Zamiana skrajnych nóżek po prostu odwraca kierunek kręcenia.

### Odczyt analogowy (`analogRead`) i PWM (`analogWrite`)
- **`analogRead(A0)`** zwraca liczbę `0..1023` (`0` = 0 V, `512` ≈ 2,5 V, `1023` = 5,0 V).
- **`analogWrite(9, val)`** generuje 8-bitowy sygnał PWM (`0..255`) na pinach sprzętowego PWM (`~`: `D3, D5, D6, D9, D10, D11`).
- Zamiana 10-bitów na 8-bitów: `raw / 4` albo `map(raw, 0, 1023, 0, 255)`.

## Okablowanie

![Schemat: potencjometr na A0 i ściemnianie LED przez PWM na D9](../images/wiring/05-potentiometer-analog-input.jpg)

| Arduino Uno | Pin elementu | Uwagi |
|-------------|--------------|-------|
| `5V` | Skrajna nóżka 1 potencjometru | Górny koniec dzielnika |
| `A0` | **Środkowa nóżka (ślizgacz)** | Napięcie `0–5 V` |
| `GND` | Skrajna nóżka 3 potencjometru | Dolny koniec dzielnika |
| `D9` (`~PWM`) | `220 Ω` → anoda LED (`+`) | Ściemniacz PWM |
| `GND` | Katoda LED (`−`) | Wspólna masa |

## Schemat ideowy

![Schemat ideowy — Lekcja 05 — Potencjometr jako wejście analogowe (ADC i ściemniacz PWM)](../images/schematics/pl/05-potentiometer-analog-input.png)

## Minimalny szkic

```cpp
// Lesson 05 - Read 10k potentiometer on A0 and dim LED on D9 via PWM
constexpr uint8_t POT_PIN = A0;
constexpr uint8_t LED_PIN = 9; // Must be a PWM (~) pin

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  int raw = analogRead(POT_PIN);         // 0 .. 1023
  int pwm = map(raw, 0, 1023, 0, 255);   // 0 .. 255
  float volts = raw * (5.0f / 1023.0f);

  analogWrite(LED_PIN, pwm);

  Serial.print("ADC="); Serial.print(raw);
  Serial.print("  V="); Serial.print(volts, 2);
  Serial.print("  PWM="); Serial.println(pwm);
  delay(80);
}
```

## Częste błędy

- **Podpięcie środkowej nóżki do `5V` lub `GND`:** przy przekręceniu do oporu robi bezpośrednie zwarcie `5V` do `GND` i przegrzewa potencjometr! Środek ZAWSZE idzie na `A0`.
- **Użycie pinu bez PWM (np. `D8`):** `analogWrite()` przeskoczy skokowo z zera na 100% przy wartości `128`.
- **Brak skalowania (`map()` / `/ 4`):** podanie `0..1023` wprost do `analogWrite()` zawija jasność 4 razy w trakcie jednego obrotu!

## Weryfikacja

1. Otwórz Serial Monitor (`9600 baud`).
2. Skręć gałkę do końca w lewo → `ADC ≈ 0`, `V ≈ 0.00`, LED zgaszona.
3. Obracaj płynnie w prawo → `ADC` rośnie do `1023`, `V ≈ 5.00`, LED płynnie się rozjaśnia.

## Dalej

1. [07 — Joystick XY i pad PS2](07-joystick-xy-and-ps2-pad.md) — dwa potencjometry w jednym drążku.
2. [13 — Diody RGB i dwukolorowe](13-rgb-and-dual-color-leds.md) — mieszanie kolorów 3 kanałami PWM.

---

### Warianty płytek

Na **`esp32-devkit`** zasil potencjometr ściśle z **`3V3`** (nigdy 5 V!) i pamiętaj o **12-bitowym ADC (`0..4095`)** na pinach ADC1 (`GPIO32–39`).

---

**Dostępne też:** [English](../en/05-potentiometer-analog-input.md)
