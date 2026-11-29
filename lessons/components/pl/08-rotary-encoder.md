# Lekcja 08 — Enkoder obrotowy inkrementalny (CLK / DT / SW)

| Pole | Wartość |
|------|---------|
| **Stage** | Inputs |
| **Etap (PL)** | Wejścia |
| **Status** | Ready |
| **Parts focus** | `rotary-encoder` |

## Podgląd komponentów

| <img src="../../../inventory/images/rotary-encoder.jpg" width="110" alt="rotary-encoder" /> |
|:---:|
| `rotary-encoder` |

## Cel

Zrozumieć, jak kwadraturowy enkoder obrotowy (`rotary-encoder`, klasa KY-040) wykrywa kierunek i liczbę kroków nieskończonego obrotu 360° przez dwa przesunięte w fazie sygnały (`CLK`, `DT`) oraz przycisk (`SW`), a następnie skokowo ściemniać diodę LED na Arduino Uno.

## Kryteria sukcesu

- [ ] Potrafisz odróżnić potencjometr (ograniczony kąt, absolutne napięcie) od enkodera inkrementalnego (obrót 360° bez końca, względne kroki cyfrowe).
- [ ] Rozumiesz dekodowanie kierunku CW vs CCW przez porównanie stanu `DT` na zboczu `CLK`.
- [ ] Kręcenie gałką skokowo rozjaśnia/ściemnia LED (`D9`) w zakresie `0..255`, a kliknięcie `SW` zeruje jasność.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/rotary-encoder.jpg" width="48" alt="rotary-encoder" /> | 1 | Moduł enkodera obrotowego | `rotary-encoder` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | LED 5 mm + rezystor 220 Ω | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md)
- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### Jak działa kodowanie kwadraturowe (`CLK` i `DT`)
- Wewnątrz `rotary-encoder` dwa styki (`CLK` = kanał A, `DT` = kanał B) przełączają się z **przesunięciem fazowym 90°** przy każdym „kliku” (~20 kroków na pełny obrót).
- W chwili opadającego zbocza **`CLK` (`HIGH → LOW`)**:
  - Jeśli `DT == HIGH` → obrót w prawo (**CW**, `licznik++`).
  - Jeśli `DT == LOW` → obrót w lewo (**CCW**, `licznik--`).
- **Zasilanie:** 5 V (`+` i `GND`) — zasila wbudowane rezystory pull-up 10 kΩ na płytce (dla pewności zawsze ustaw też `INPUT_PULLUP` w kodzie, szczególnie na `SW`!).
- **Po co przerwanie sprzętowe `D2` (`INT0`)?** Przy szybkim kręceniu zwykłe odpytywanie w `loop()` z `delay()` gubi impulsy; przerwanie sprzętowe łapie każdy skok!

## Okablowanie

![Schemat: enkoder obrotowy na D2/D3/D4 i dioda PWM na D9](../images/wiring/08-rotary-encoder.jpg)

| Arduino Uno | `rotary-encoder` / Część | Uwagi |
|-------------|--------------------------|-------|
| `5V` | `+` (VCC) | Zasilanie pull-upów płytki |
| `GND` | `GND` | Wspólna masa |
| `D2` (`INT0`) | `CLK` | Pin przerwania sprzętowego |
| `D3` | `DT` | Odczyt kierunku obrotu |
| `D4` | `SW` | Przycisk w gałce (`INPUT_PULLUP`) |
| `D9` (`~PWM`) | `220 Ω` → anoda LED (`+`) → `GND` | Jasność skokowa `0..255` |

## Schemat ideowy

![Schemat ideowy — Lekcja 08 — Enkoder obrotowy inkrementalny (CLK / DT / SW)](../images/schematics/pl/08-rotary-encoder.png)

## Minimalny szkic

```cpp
// Lesson 08 - Quadrature rotary encoder on D2/D3 + push reset on D4 -> PWM LED on D9
constexpr uint8_t PIN_CLK = 2; // INT0
constexpr uint8_t PIN_DT  = 3;
constexpr uint8_t PIN_SW  = 4;
constexpr uint8_t PIN_LED = 9;

volatile int brightness = 0;
volatile unsigned long lastStepUs = 0;

void onClockFall() {
  unsigned long now = micros();
  if (now - lastStepUs < 3000UL) return; // 3 ms contact debounce
  lastStepUs = now;

  // Compare DT to CLK on falling edge to determine direction
  if (digitalRead(PIN_DT) == HIGH) brightness += 15;
  else                             brightness -= 15;
  if (brightness < 0)   brightness = 0;
  if (brightness > 255) brightness = 255;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_CLK, INPUT_PULLUP);
  pinMode(PIN_DT,  INPUT_PULLUP);
  pinMode(PIN_SW,  INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);

  attachInterrupt(digitalPinToInterrupt(PIN_CLK), onClockFall, FALLING);
  Serial.println("Turn knob to dim LED; click knob to reset to 0.");
}

void loop() {
  if (digitalRead(PIN_SW) == LOW) {
    noInterrupts();
    brightness = 0;
    interrupts();
    delay(200); // Simple button debounce
  }

  noInterrupts();
  int val = brightness;
  interrupts();

  analogWrite(PIN_LED, val);
  static int lastPrinted = -1;
  if (val != lastPrinted) {
    Serial.print("Brightness PWM: ");
    Serial.println(val);
    lastPrinted = val;
  }
}
```

## Częste błędy

- Wywołanie `Serial.print()` wewnątrz przerwania `onClockFall()` → zawiesza Arduino! W przerwaniu zmieniaj tylko zmienne `volatile`.
- Brak filtracji drgań styków (`3000UL` µs) → pojedynczy obrót przeskakuje o kilka kroków lub cofa wynik.
- Oczekiwanie, że enkoder zapamięta pozycję po odłączeniu zasilania (to enkoder względny; stan trzeba zapisać w EEPROM).

## Weryfikacja

1. Obrót w prawo → Serial zwiększa wartość co +15 aż do `255`, a LED na `D9` się rozjaśnia.
2. Obrót w lewo → płynnie schodzi do `0`.
3. Wciśnięcie gałki → natychmiast resetuje `Brightness PWM: 0` i gasi diodę.

## Dalej

1. [09 — Klawiatura matrycowa 4×4](09-keypad-4x4.md) — 16 przycisków na zaledwie 8 pinach.
2. [20 — Wyświetlacze I2C LCD 1602 i OLED](20-lcd1602-and-oled-i2c.md) — przewijane menu sterowane tą gałką!

---

**Dostępne też:** [English](../en/08-rotary-encoder.md)
