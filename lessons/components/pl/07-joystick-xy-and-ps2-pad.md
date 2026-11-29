# Lekcja 07 — Joystick 2-osiowy XY i moduł PS2

| Pole | Wartość |
|------|---------|
| **Stage** | Inputs |
| **Etap (PL)** | Wejścia |
| **Status** | Ready |
| **Parts focus** | `joystick-xy`, `ps2-joystick` |

## Podgląd komponentów

| <img src="../../../inventory/images/joystick-xy.jpg" width="110" alt="joystick-xy" /> | <img src="../../../inventory/images/ps2-joystick.jpg" width="110" alt="ps2-joystick" /> |
|:---:|:---:|
| `joystick-xy` | `ps2-joystick` |

## Cel

Zrozumieć, jak 2-osiowy joystick (`joystick-xy`) łączy dwa potencjometry 10 kΩ i przycisk pod gałką, odczytać `VRx`, `VRy` oraz `SW` na Arduino Uno z martwą strefą na środku oraz poznać różnicę napięciową (3,3 V) modułu `ps2-joystick`.

## Kryteria sukcesu

- [ ] Znasz rolę wszystkich 5 pinów `joystick-xy` (`GND`, `+5V`, `VRx`, `VRy`, `SW`).
- [ ] Włączyłeś `INPUT_PULLUP` na `SW` (`D2`) i zastosowałeś martwą strefę ±45 wokół środka `~512`.
- [ ] Ruch drążkiem wypisuje czyste wartości `-100..+100%` w Serial Monitorze, a wciśnięcie drążka zapala LED na `D8`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/joystick-xy.jpg" width="48" alt="joystick-xy" /> | 1 | Moduł joysticka XY (2 osie + klik) | `joystick-xy` |
| <img src="../../../inventory/images/ps2-joystick.jpg" width="48" alt="ps2-joystick" /> | 1 | (Dla porównania) Moduł pada PS2 | `ps2-joystick` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | LED 5 mm + rezystor 220 Ω | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md)
- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### 1. Joystick XY (`joystick-xy`, klasa KY-023)
- Wewnątrz mechanizmu pracują **dwa prostopadłe potencjometry 10 kΩ** (`VRx` i `VRy`) oraz **przycisk chwilowy (`SW`)** pod drążkiem.
- **Zasilanie:** 5 V (`+5V`, `GND`), pobór ~1 mA.
- **Wyjścia:**
  - `VRx` i `VRy`: napięcie analogowe `0–5 V` → `analogRead()` daje `0..1023`, w spoczynku ~`512`.
  - `SW`: zwiera do `GND` po wciśnięciu (active-LOW — wymaga `pinMode(SW, INPUT_PULLUP)`!).
- **Po co martwa strefa (deadzone)?** Sprężyna rzadko wraca dokładnie na `512` (zwykle `495–530`). Traktowanie `|odczyt - 512| < 45` jako `0` sprawia, że silniki i serwa stoją spokojnie po puszczeniu drążka!

### 2. Moduł pada PS2 (`ps2-joystick`, Kit 02)
- Zwykle to płytka z gniazdem lub wyprowadzeniami kontrolera PlayStation (`DATA`, `CMD`, `ATT/CS`, `CLK`, `3.3V`, `GND`).
- **Krytyczna uwaga o napięciu:** kontrolery PS2 pracują na **logice 3,3 V** — nie podawaj 5 V na pin `3.3V`! Sprawdź przed podpięciem, czy Twój egzemplarz z Kit 02 to prosty analogowy drążek (`joystick-xy`) czy 3,3 V moduł protokołu PS2 (biblioteka `PS2X_lib`).

## Okablowanie

![Schemat: joystick XY podłączony do Uno (A0/A1/D2) z diodą LED na D8](../images/wiring/07-joystick-xy-and-ps2-pad.jpg)

| Arduino Uno | Moduł / Część | Uwagi |
|-------------|---------------|-------|
| `5V` | `joystick-xy` `+5V` | Zasilanie 5 V |
| `GND` | `joystick-xy` `GND` | Wspólna masa |
| `A0` | `joystick-xy` `VRx` | Oś pozioma (`0..1023`) |
| `A1` | `joystick-xy` `VRy` | Oś pionowa (`0..1023`) |
| `D2` | `joystick-xy` `SW` | `INPUT_PULLUP` (active-LOW) |
| `D8` | `220 Ω` → anoda LED (`+`) → `GND` | Świeci przy kliknięciu drążka |

## Schemat ideowy

![Schemat ideowy — Lekcja 07 — Joystick 2-osiowy XY i moduł PS2](../images/schematics/pl/07-joystick-xy-and-ps2-pad.png)

## Minimalny szkic

```cpp
// Lesson 07 - Read XY joystick with deadzone + click LED on D8
constexpr uint8_t PIN_VRX = A0;
constexpr uint8_t PIN_VRY = A1;
constexpr uint8_t PIN_SW  = 2;
constexpr uint8_t PIN_LED = 8;
constexpr int DEADZONE = 45;

int readAxisPercent(uint8_t pin) {
  int delta = analogRead(pin) - 512;
  if (abs(delta) < DEADZONE) return 0;
  return constrain(map(delta, -512, 511, -100, 100), -100, 100);
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_SW, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
}

void loop() {
  int x = readAxisPercent(PIN_VRX);
  int y = readAxisPercent(PIN_VRY);
  bool clicked = (digitalRead(PIN_SW) == LOW);

  digitalWrite(PIN_LED, clicked ? HIGH : LOW);

  Serial.print("X="); Serial.print(x);
  Serial.print("%  Y="); Serial.print(y);
  Serial.print("%  SW="); Serial.println(clicked ? "PRESSED" : "open");
  delay(100);
}
```

## Częste błędy

- Brak `INPUT_PULLUP` na `SW` → odczyt kliknięcia pływa losowo.
- Brak martwej strefy → puszczony drążek daje `+3%` albo `-4%`, powodując drgania serwa/robota.
- Podpięcie 3,3 V modułu `ps2-joystick` wprost pod 5 V bez sprawdzenia płytki.

## Weryfikacja

1. Puszczony drążek → Serial wypisuje `X=0% Y=0% SW=open`, LED zgaszona.
2. Wychylenie w 4 strony → płynne dojście do `±100%`.
3. Wciśnięcie drążka → `SW=PRESSED` i zapalenie LED na `D8`.

## Dalej

1. [08 — Enkoder obrotowy](08-rotary-encoder.md) — nieskończony obrót 360° z liczeniem kroków.
2. [28 — Serwo SG90 i silnik krokowy](28-servo-sg90-and-stepper-28byj48.md) — sterowanie serwem z joysticka!

---

**Dostępne też:** [English](../en/07-joystick-xy-and-ps2-pad.md)
