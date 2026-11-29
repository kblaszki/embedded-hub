# Lekcja 02 — Miganie wyjścia cyfrowego

| Pole | Wartość |
|------|---------|
| **Stage** | Fundamentals |
| **Etap (PL)** | Podstawy |
| **Status** | Ready |
| **Parts focus** | `arduino-uno-r3`, cyfrowe wyjście GPIO, zewnętrzna LED + `resistor-220` |

## Podgląd komponentów

| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="110" alt="arduino-uno-r3" /> | <img src="../../../inventory/images/resistor-220.jpg" width="110" alt="resistor-220" /> |
|:---:|:---:|
| `arduino-uno-r3` | `resistor-220` |

## Cel

Wgrać szkic, który przełącza pin cyfrowy HIGH/LOW, żeby LED migała. Zrozumieć `setup` / `loop`, `pinMode`, `digitalWrite` i blokujące `delay` — najpierw na diodzie wbudowanej, potem na LED na breadboardzie.

## Kryteria sukcesu

- [ ] Potrafisz wgrać szkic z Arduino IDE (lub CLI) na Uno i zobaczyć miganie `LED_BUILTIN`.
- [ ] Zmienisz czasy włączenia/wyłączenia w kodzie i wyjaśnisz, że `delay` blokuje MCU.
- [ ] Przeniesiesz miganie na zewnętrzną LED na wybranym pinie (np. D8) z rezystorem szeregowym, używając umiejętności z lekcji 01.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/usb-cable-uno.jpg" width="48" alt="usb-cable-uno" /> | 1 | Kabel USB | `usb-cable-uno` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Płytka stykowa | `breadboard` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> | 1 | LED 5 mm | `led-5mm` (lub wariant koloru) |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Rezystor 220 Ω | `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | kilka | Przewody | `jumper-wires` |

## Wymagania wstępne

- [01 — Płytka stykowa, LED, rezystor](01-breadboard-led-resistor.md)

## Pojęcia

- **`setup()`** — raz po restarcie/zasileniu. Tu konfiguracja pinów.
- **`loop()`** — w nieskończoność. Tu wzorzec migania.
- **`pinMode(pin, OUTPUT)`** — pin wystawia HIGH (~5 V na Uno) lub LOW (~0 V).
- **`digitalWrite(pin, HIGH|LOW)`** — ustaw poziom.
- **`LED_BUILTIN`** — na klasycznym Uno to pin **13** (dioda na płytce).
- **`delay(ms)`** — czeka i nic innego nie robi. OK na pierwsze miganie; później zastąpisz timingiem nieblokującym (`millis`), gdy jednocześnie czytasz czujniki.

## Okablowanie

![Schemat: miganie wyjścia cyfrowego (D8 -> 220 Ohm -> LED)](../images/wiring/02-digital-output-blink.jpg)

### Część A — tylko dioda wbudowana

Breadboard niepotrzebny. Wgraj i obserwuj LED przy pinie 13.

### Część B — zewnętrzna LED

| MCU | Część | Uwagi |
|-----|-------|-------|
| D8 (przykład) | → 220 Ω → anoda LED | Dowolny pin cyfrowy; zmień stałą w kodzie |
| Katoda LED | GND | Wspólna masa z Uno |
| Uno GND | Szyna `-` | Opcjonalne uporządkowanie |

W tej lekcji **nie** zasilaj LED z `5V` — źródłem musi być GPIO, żeby szkic sterował wł./wył.

## Schemat ideowy

![Schemat ideowy — Lekcja 02 — Miganie wyjścia cyfrowego](../images/schematics/pl/02-digital-output-blink.png)

## Minimalny szkic

```cpp
// Lesson 02 — blink LED_BUILTIN, then switch LED_PIN to 8 for the breadboard LED.

constexpr uint8_t LED_PIN = LED_BUILTIN;  // use 8 for external LED on D8
constexpr unsigned ON_MS = 500;
constexpr unsigned OFF_MS = 500;

void setup() {
  pinMode(LED_PIN, OUTPUT);
}

void loop() {
  digitalWrite(LED_PIN, HIGH);
  delay(ON_MS);
  digitalWrite(LED_PIN, LOW);
  delay(OFF_MS);
}
```

Zmień `ON_MS` / `OFF_MS`, wgraj ponownie i sprawdź, że okres się zmienia.

## Częste błędy

- Zła płytka/port w IDE — upload się nie udaje albo miga inna płytka.
- Zewnętrzna LED nadal na `5V` zamiast GPIO — szkic nic nie robi.
- Brak rezystora szeregowego przy zewnętrznej LED.
- Pin 13: zewnętrzne okablowanie i dioda wbudowana dzielą ten sam pin na Uno.

## Weryfikacja

1. Część A: dioda wbudowana miga w wybranym interwale.
2. Część B: `LED_PIN = 8`, D8 → rezystor → LED → GND, upload — miga LED na breadboardzie; wbudowana może zostać ciemna, jeśli nie używasz pinu 13.
3. Zmniejsz `ON_MS` o połowę — po wgraniu miganie wygląda szybciej.

## Dalej

1. [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md) — odczyt wejścia cyfrowego i sterowanie LED.
2. Później: jasność PWM (`analogWrite` na pinach `~`).
3. Później: nieblokujące miganie z `millis` przy odczycie czujników.

---

### Warianty płytek

Na **ESP32** `LED_BUILTIN` może być inny lub go brakować; wybierz jawne GPIO i pamiętaj o logice **3.3 V**. Tę lekcję trzymaj na Uno do etapu Wireless.

### Wskazówki pod projekty końcowe

„Heartbeat” / diody statusu w robotach i stacjach zwykle zaczynają od cyfrowego migania, potem rosną w zakodowane wzorce (błąd vs OK).

### Zobacz też

Opcjonalnie: [projects/00-blink](../../../projects/00-blink/) — ten sam pomysł jako pełny projekt w repo.

---

**Dostępne też:** [English](../en/02-digital-output-blink.md)
