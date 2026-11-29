# Lekcja 14 — Buzzery aktywne i pasywne

| Pole | Wartość |
|------|---------|
| **Stage** | Outputs |
| **Etap (PL)** | Wyjścia |
| **Status** | Ready |
| **Parts focus** | `buzzer-module`, `buzzer-active`, `buzzer-passive-small` |

## Podgląd komponentów

| <img src="../../../inventory/images/buzzer-module.jpg" width="110" alt="buzzer-module" /> | <img src="../../../inventory/images/buzzer-active.jpg" width="110" alt="buzzer-active" /> | <img src="../../../inventory/images/buzzer-passive-small.jpg" width="110" alt="buzzer-passive-small" /> |
|:---:|:---:|:---:|
| `buzzer-module` | `buzzer-active` | `buzzer-passive-small` |

## Cel

Odróżnić w kilka sekund buzzer aktywny (`buzzer-active`) od pasywnego (`buzzer-passive-small`), zrozumieć różnicę między sterowaniem stałym `HIGH/LOW` a falą prostokątną `tone()` oraz zbudować prosty układ sygnalizacji / melodii wyzwalanej przyciskiem na Arduino Uno.

## Kryteria sukcesu

- [ ] Potrafisz wizualnie i elektrycznie odróżnić buzzer **aktywny** (wbudowany generator, jeden stały pisk na 5 V DC) od **pasywnego** (wymaga `tone()`, gra dowolne nuty).
- [ ] Wiesz, że `tone()` korzysta na Uno z **Timer2** (wyłączając chwilowo PWM na `D3` i `D11`).
- [ ] Wciśnięcie przycisku na `D2` uruchamia sygnał alarmowy (`buzzer-active`) lub melodię (`buzzer-passive-small`) na `D8`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/buzzer-active.jpg" width="48" alt="buzzer-active" /> <img src="../../../inventory/images/buzzer-passive-small.jpg" width="48" alt="buzzer-passive-small" /> | 1 | Buzzer aktywny lub pasywny | `buzzer-active`, `buzzer-passive-small` lub `buzzer-module` |
| <img src="../../../inventory/images/pushbutton-tactile.jpg" width="48" alt="pushbutton-tactile" /> | 1 | Przycisk taktowy | `pushbutton-tactile` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md)

## Pojęcia

### Buzzer aktywny vs pasywny (5 V, ~15–30 mA)

| Cecha | Aktywny (`buzzer-active`) | Pasywny (`buzzer-passive-small`) |
|-------|---------------------------|----------------------------------|
| Wygląd od spodu | Zalany czarną żywicą + często biała naklejka z góry | Widoczna zielona płytka PCB od spodu |
| Test na 5 V DC | Piszczy ciągle (~2,3 kHz) | Pojedyncze ciche *kliknięcie* i cisza |
| Sterowanie Arduino | `digitalWrite(pin, HIGH)` *(lub `LOW` na płytkach 3-pin active-LOW!)* | `tone(pin, freqHz, czasMs)` + `noTone(pin)` |
| Granie melodii? | Nie (tylko jeden stały ton) | **Tak** — dowolna częstotliwość (~100 Hz – 5 kHz) |

- **Uwaga na 3-pinowe płytki (`VCC`, `I/O`, `GND`):** niektóre `buzzer-module` z Kit 01 mają na płytce tranzystor PNP i działają jako **active-LOW** (piszczą przy `LOW`!). Jeśli piszczy bez przerwy po uruchomieniu, odwróć stany `HIGH`/`LOW`.

## Okablowanie

![Schemat: buzzer na D8 wyzwalany przyciskiem na D2](../images/wiring/14-buzzers-active-and-passive.jpg)

| Arduino Uno | Buzzer / Przycisk | Uwagi |
|-------------|-------------------|-------|
| `D8` | Buzzer `S` / `I/O` / `+` | Pin sygnałowy (~20 mA) |
| `5V` *(tylko płytki 3-pin)* | Buzzer `VCC` | Pomiń dla gołych 2-pinowych |
| `GND` | Buzzer `GND` (`−`) | Wspólna masa |
| `D2` (`INPUT_PULLUP`) | `pushbutton-tactile` → `GND` | Wyzwala pisk / melodię |

## Schemat ideowy

![Schemat ideowy — Lekcja 14 — Buzzery aktywne i pasywne](../images/schematics/pl/14-buzzers-active-and-passive.png)

## Minimalny szkic (dla buzzera aktywnego i pasywnego)

```cpp
// Lesson 14 - Button on D2 plays alert (active) or melody (passive) on D8
constexpr uint8_t BTN_PIN = 2;
constexpr uint8_t BUZ_PIN = 8;

// Set false for buzzer-active (DC HIGH); true for buzzer-passive-small (tone())
constexpr bool IS_PASSIVE = true;

const int MELODY[] = { 262, 294, 330, 392, 523 }; // C4, D4, E4, G4, C5

void setup() {
  pinMode(BTN_PIN, INPUT_PULLUP);
  pinMode(BUZ_PIN, OUTPUT);
  digitalWrite(BUZ_PIN, LOW);
}

void loop() {
  if (digitalRead(BTN_PIN) == LOW) {
    if (IS_PASSIVE) {
      for (int i = 0; i < 5; i++) {
        tone(BUZ_PIN, MELODY[i], 140);
        delay(170);
      }
      noTone(BUZ_PIN);
    } else {
      // Short triple alert beep for active buzzer
      for (int i = 0; i < 3; i++) {
        digitalWrite(BUZ_PIN, HIGH); delay(100);
        digitalWrite(BUZ_PIN, LOW);  delay(100);
      }
    }
    delay(250); // Debounce
  }
}
```

## Częste błędy

- Wysyłanie `digitalWrite(HIGH)` na `buzzer-passive-small` → słychać tylko ciche kliknięcie! Ustaw `IS_PASSIVE = true`.
- Używanie `tone()` na `buzzer-active` → zamiast czystych dźwięków słychać charczenie.
- Jednoczesne używanie `tone()` oraz PWM na `D3`/`D11` (oba korzystają z Timer2!).

## Weryfikacja

1. Naciśnij przycisk na `D2` → pasywny zagra 5-nutową melodię; aktywny wyda 3 krótkie sygnały.
2. Puść przycisk → pełna cisza (jeśli 3-pinowy aktywny piszczy stale, odwróć `HIGH`/`LOW` — jest active-LOW!).

## Dalej

1. [15 — Przekaźnik 1-kanałowy](15-relay-1ch-switching.md) — przełączanie osobnych obwodów mocy.

---

### Zobacz też

Opcjonalnie: [projects/03-buzzer](../../../projects/03-buzzer/).

---

**Dostępne też:** [English](../en/14-buzzers-active-and-passive.md)
