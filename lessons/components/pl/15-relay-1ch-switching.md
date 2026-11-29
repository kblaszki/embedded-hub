# Lekcja 15 — Przekaźnik 1-kanałowy z optoizolacją (5 V)

| Pole | Wartość |
|------|---------|
| **Stage** | Outputs |
| **Etap (PL)** | Wyjścia |
| **Status** | Ready |
| **Parts focus** | `relay-1ch` |

## Podgląd komponentów

| <img src="../../../inventory/images/relay-1ch.jpg" width="110" alt="relay-1ch" /> |
|:---:|
| `relay-1ch` |

## Cel

Zrozumieć, jak przekaźnik elektromagnetyczny (`relay-1ch`) z cewką 5 V i transoptorem przełącza całkowicie odizolowany obwód styków (`COM`, `NO`, `NC`), opanować bezpieczny start dla sterowania active-LOW oraz przełączać przyciskiem bezpieczny obwód 5 V z diodą LED na Arduino Uno.

## Kryteria sukcesu

- [ ] Rozumiesz rolę wszystkich 6 wyprowadzeń `relay-1ch`: strony sterującej (`VCC`, `GND`, `IN`) oraz odizolowanych styków (`COM`, `NO`, `NC`).
- [ ] Znasz logikę **active-LOW** (`LOW` = cewka załączona, `HIGH` = wyłączona) i wiesz, jak uniknąć kliknięcia przy starcie (zapis `HIGH` przed `pinMode(OUTPUT)`).
- [ ] Naciśnięcie przycisku na `D2` daje wyraźne mechaniczne *kliknięcie* i przełącza odizolowaną LED 5 V wpiętą między `COM` i `NO`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/relay-1ch.jpg" width="48" alt="relay-1ch" /> | 1 | Moduł przekaźnika 1-kanałowego (low-level trigger) | `relay-1ch` |
| <img src="../../../inventory/images/pushbutton-tactile.jpg" width="48" alt="pushbutton-tactile" /> | 1 | Przycisk taktowy | `pushbutton-tactile` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | LED 5 mm + rezystor 220 Ω *(bezpieczne obciążenie 5 V)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md)
- [06 — Tranzystory i silniki DC](06-transistors-and-dc-motors.md)

## Pojęcia

### Jak działa przekaźnik 1-kanałowy
Wewnątrz niebieskiej kostki jest **cewka elektromagnesu (5 V, ~70–90 mA)**, która fizycznie przyciąga metalowy styk:
- **Strona sterująca (3 piny):** `VCC` (5 V), `GND` i `IN` (wyzwalanie stanem niskim przez wbudowany transoptor, tranzystor i diodę gaszącą).
- **Strona styków roboczych (3 zaciski śrubowe — odizolowane elektrycznie od Arduino!):**
  - **`COM` (Common / Wspólny):** ruchomy styk środkowy.
  - **`NO` (Normally Open):** rozwarty w spoczynku; **zwiera się z `COM` po załączeniu przekaźnika** (najczęstsze użycie!).
  - **`NC` (Normally Closed):** zwarty w spoczynku; **rozwiera się po załączeniu przekaźnika**.
- **Sztuczka na czysty start (active-LOW):** skoro `IN == LOW` załącza cewkę, w `setup()` zawsze najpierw ustaw stan spoczynkowy (`HIGH`), a dopiero potem `pinMode(RELAY_PIN, OUTPUT)`!
- **Zakaz PWM!** Przekaźnik to mechaniczny przełącznik (czas przełączania ~10 ms, żywotność ~100 tys. cykli) — **nigdy** nie wywołuj `analogWrite()` na pinie przekaźnika!

## Okablowanie

![Schemat: przekaźnik 1-kanałowy na D7 sterowany przyciskiem D2 przełączający LED 5 V](../images/wiring/15-relay-1ch-switching.jpg)

| Węzeł | Połączenie | Uwagi |
|-------|------------|-------|
| Uno `5V` | `relay-1ch` `VCC` | Cewka pobiera ~70 mA (przy 2+ przekaźnikach użyj zewnętrznego 5 V) |
| Uno `GND` | `relay-1ch` `GND` | Masa strony sterującej |
| Uno `D7` | `relay-1ch` `IN` | Active-LOW (`LOW` = ON, `HIGH` = OFF) |
| Uno `D2` (`INPUT_PULLUP`) | `pushbutton-tactile` → `GND` | Przełącza przekaźnik |
| Zasilanie `5V` *(bezpieczne demo)* | `relay-1ch` **`COM`** | Wejście pętli obciążenia |
| `relay-1ch` **`NO`** | `220 Ω` → anoda LED (`+`) → `GND` | Świeci, gdy przekaźnik kliknie ON |

## Schemat ideowy

![Schemat ideowy — Lekcja 15 — Przekaźnik 1-kanałowy z optoizolacją (5 V)](../images/schematics/pl/15-relay-1ch-switching.png)

## Minimalny szkic (przełączanie przekaźnika przyciskiem)

```cpp
// Lesson 15 - Button (D2) toggles active-LOW 1-channel relay (D7)
constexpr uint8_t BTN_PIN   = 2;
constexpr uint8_t RELAY_PIN = 7;

// Set true for standard low-level trigger relay-1ch boards
constexpr bool ACTIVE_LOW = true;
bool relayOn = false;

void applyRelay(bool on) {
  digitalWrite(RELAY_PIN, (on ^ ACTIVE_LOW) ? HIGH : LOW);
}

void setup() {
  Serial.begin(9600);
  // Pre-load OFF level BEFORE setting OUTPUT to avoid a boot click!
  applyRelay(false);
  pinMode(RELAY_PIN, OUTPUT);
  pinMode(BTN_PIN, INPUT_PULLUP);
  Serial.println("Press D2 button to toggle relay...");
}

void loop() {
  if (digitalRead(BTN_PIN) == LOW) {
    relayOn = !relayOn;
    applyRelay(relayOn);
    Serial.println(relayOn ? "Relay ON (COM-NO closed)" : "Relay OFF (COM-NO open)");
    delay(250); // Debounce + prevents rapid coil chatter
  }
}
```

## Częste błędy

- **Używanie `analogWrite()` albo szybkie przełączanie >1 Hz:** niszczy mechaniczne styki w kilka minut.
- **Oczekiwanie, że z `NO`/`COM` samo popłynie napięcie:** `COM`/`NO`/`NC` to tylko „suchy” przełącznik — zasilanie obwodu roboczego podłączasz sam!
- **Zasilanie prądożernych silników z pinu `5V` Uno przez przekaźnik:** cięższe obciążenia zawsze zasilaj z osobnego zasilacza.

## Weryfikacja

1. Po starcie: przekaźnik milczy, LED na `NO` zgaszona.
2. Naciśnij przycisk `D2`: słyszalne *KLIK*, zapala się dioda na module i świeci LED na `NO`.
3. Naciśnij ponownie: *KLIK*, LED gaśnie.

## Dalej

1. [16 — Rejestr przesuwny 74HC595](16-74hc595-shift-register.md) — 8 wyjść z zaledwie 3 pinów Arduino.

---

### Bezpieczeństwo

**NIGDY nie podłączaj napięcia sieciowego 230 V AC do otwartego przekaźnika na biurku!** Ćwicz wyłącznie na bezpiecznych napięciach stałych `5–12 V DC`.

### Zobacz też

Opcjonalnie: [projects/07-joystick-sound-relay](../../../projects/07-joystick-sound-relay/).

---

**Dostępne też:** [English](../en/15-relay-1ch-switching.md)
