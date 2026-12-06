# Lekcja 21 — Czujniki światła (LDR), płomienia i dźwięku

| Pole | Wartość |
|------|---------|
| **Stage** | Sensors |
| **Etap (PL)** | Czujniki |
| **Status** | Ready |
| **Parts focus** | `photoresistor`, `resistor-10k`, `flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity` |

## Podgląd komponentów

| <img src="../../../inventory/images/photoresistor.jpg" width="110" alt="photoresistor" /> | <img src="../../../inventory/images/resistor-10k.jpg" width="110" alt="resistor-10k" /> | <img src="../../../inventory/images/flame-sensor.jpg" width="110" alt="flame-sensor" /> | <img src="../../../inventory/images/sound-sensor.jpg" width="110" alt="sound-sensor" /> | <img src="../../../inventory/images/sound-microphone.jpg" width="110" alt="sound-microphone" /> | <img src="../../../inventory/images/mic-sensitivity.jpg" width="110" alt="mic-sensitivity" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `photoresistor` | `resistor-10k` | `flame-sensor` | `sound-sensor` | `sound-microphone` | `mic-sensitivity` |

## Cel

Zrozumieć działanie **dzielnika napięcia** (goły `photoresistor` + `resistor-10k`) oraz **modułów z komparatorem LM393 (`AO` + `DO`)** (`flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity`), wyregulować próg niebieskim potencjometrem i zbudować alarm świetlny/dźwiękowy (`D8` LED + `D9` buzzer) na Arduino Uno.

## Kryteria sukcesu

- [ ] Potrafisz złożyć dzielnik 10 kΩ (`5V → LDR → A0 → 10 kΩ → GND`) dla gołego `photoresistor` i wiesz, dlaczego `analogRead(A0)` rośnie w jasności, a spada w ciemności.
- [ ] Rozróżniasz wyjście analogowe `AO` (surowy poziom/fala) od cyfrowego `DO` (próg z komparatora LM393 regulowany śrubką).
- [ ] Zasłonięcie LDR, klaśnięcie obok mikrofonu lub skierowanie pilota IR/płomienia na `flame-sensor` uruchamia LED na `D8` i buzzer na `D9`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/photoresistor.jpg" width="48" alt="photoresistor" /> <img src="../../../inventory/images/resistor-10k.jpg" width="48" alt="resistor-10k" /> | 1 | Fotorezystor (LDR) + rezystor 10 kΩ *(dzielnik napięcia)* | `photoresistor`, `resistor-10k` |
| <img src="../../../inventory/images/flame-sensor.jpg" width="48" alt="flame-sensor" /> <img src="../../../inventory/images/sound-sensor.jpg" width="48" alt="sound-sensor" /> | 1 | *(Lub zamiennie)* Czujnik płomienia / dźwięku / mikrofonu | `flame-sensor`, `sound-sensor`, `sound-microphone`, `mic-sensitivity` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Dioda LED 5 mm + 220 Ω + buzzer aktywny | `led-5mm`, `resistor-220`, `buzzer-active` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)
- [14 — Buzzery aktywne i pasywne](14-buzzers-active-and-passive.md)

## Pojęcia

### Wszystkie 6 czujników środowiskowych w tej lekcji

| `parts.yaml` id | Typ wyjścia | Jak reaguje |
|-----------------|-------------|-------------|
| `photoresistor` + `resistor-10k` | Dzielnik napięcia → `A0` | Rezystancja spada z ~1 MΩ (ciemno) do ~1 kΩ (jasno). W układzie `5V → LDR → A0 → 10k → GND`: **jasno = wysokie `A0` (~800–980)**, **ciemno = niskie `A0` (~50–250)**. |
| `flame-sensor` | `AO` + `DO` (czarna fotodioda IR 760–1100 nm) | Wykrywa **podczerwień z płomienia** (reaguje też na pilota IR i słońce!). Przy wykryciu `AO` zwykle **spada**, a `DO` zmienia stan. |
| `sound-sensor` / `sound-microphone` | `AO` + `DO` (mikrofon elektretowy + LM393) | `AO` daje szybkie wahania napięcia wokół połowy skali (~512); `DO` daje krótki impuls przy klaśnięciu głośniejszym niż próg potencjometru. |
| `mic-sensitivity` (KY-037) | `AO` + `DO` (większy mikrofon o wysokiej czułości) | Bardziej czuła wersja `sound-microphone`. **Wskazówka:** impuls klaśnięcia trwa tylko ~5–20 ms, więc **nie używaj `delay(500)`** w pętli odczytu! |

## Okablowanie

![Schemat: dzielnik LDR oraz czujniki płomienia i dźwięku na A0/D2 z LED D8 i buzzerem D9](../images/wiring/21-light-flame-and-sound-sensors.svg)

| Arduino Uno | Czujnik / Wyjście | Uwagi |
|-------------|-------------------|-------|
| `5V` | `VCC` czujnika *(lub górna nóżka `photoresistor`)* | Zasilanie 5 V |
| `GND` | `GND` czujnika *(lub dolna nóżka `resistor-10k`)* | Wspólna masa |
| `A0` | `AO` czujnika *(lub punkt środkowy między `photoresistor` a `resistor-10k`)* | Odczyt analogowy `0–1023` |
| `D2` | `DO` czujnika *(moduły 4-pinowe LM393)* | Wyjście progowe |
| `D8` | `220 Ω` → anoda LED → `GND` | Alarm wizualny |
| `D9` | `buzzer-active` `+` → `GND` | Alarm dźwiękowy |

## Schemat ideowy

![Schemat ideowy — Lekcja 21 — Czujniki światła (LDR), płomienia i dźwięku](../images/schematics/pl/21-light-flame-and-sound-sensors.png)

## Minimalny szkic (obsługuje LDR, płomień ORAZ czujniki dźwięku!)

```cpp
// Lesson 21 - Read AO (A0) + DO (D2) with non-blocking alert on LED (D8) & Buzzer (D9)
constexpr uint8_t AO_PIN  = A0;
constexpr uint8_t DO_PIN  = 2;
constexpr uint8_t LED_PIN = 8;
constexpr uint8_t BUZ_PIN = 9;

// Mode: 0 = LDR darkness alarm (AO < 350), 1 = LM393 DO trigger (sound/flame)
constexpr uint8_t MODE = 0;

unsigned long lastPrintMs = 0;
unsigned long alertUntilMs = 0;

void setup() {
  Serial.begin(9600);
  pinMode(DO_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZ_PIN, OUTPUT);
}

void loop() {
  int ao = analogRead(AO_PIN);
  int d0 = digitalRead(DO_PIN);
  unsigned long now = millis();

  // Trigger alert without blocking so brief sound claps are never missed!
  bool triggered = (MODE == 0) ? (ao < 350) : (d0 == HIGH);
  if (triggered) {
    alertUntilMs = now + 250; // Latch alert visible/audible for 250 ms
  }

  bool alertOn = (now < alertUntilMs);
  digitalWrite(LED_PIN, alertOn ? HIGH : LOW);
  digitalWrite(BUZ_PIN, alertOn ? HIGH : LOW);

  if (now - lastPrintMs >= 200) {
    lastPrintMs = now;
    Serial.print("AO="); Serial.print(ao);
    Serial.print(" | DO="); Serial.println(d0);
  }
}
```

## Częste błędy

- **Wpięcie gołego `photoresistor` prosto między `5V` a `A0` bez rezystora 10 kΩ do `GND`:** `A0` będzie stale pokazywał ~`1023`! Czujnik rezystancyjny ZAWSZE potrzebuje drugiego rezystora w dzielniku.
- **Złe wyregulowanie potencjometru na `sound-microphone`:** kręć powoli śrubką w ciszy, aż dioda `DO` na module *ledwo zgaśnie*, a potem klaśnij!
- **Traktowanie `flame-sensor` jako prawdziwego czujnika ppoż.:** to wyłącznie edukacyjny fotodetektor podczerwieni (wyzwoli go nawet słońce lub żarówka).

## Weryfikacja

1. Z `MODE = 0` i dzielnikiem LDR: zasłoń fotorezystor palcem → `AO` spada poniżej `350`, zapalają się LED `D8` i buzzer `D9`!
2. Podmień na `sound-sensor` lub `flame-sensor`, ustaw `MODE = 1`, wyreguluj potencjometr i klaśnij lub skieruj pilot IR → alarm działa natychmiast!

## Dalej

1. [22 — Czujniki temperatury i wilgotności (NTC, LM35, DS18B20, DHT)](22-temperature-and-humidity-sensors.md) — termometry analogowe i cyfrowe.

---

### Zobacz też

Opcjonalnie: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/) oraz [projects/07-joystick-sound-relay](../../../projects/07-joystick-sound-relay/).

---

**Dostępne też:** [English](../en/21-light-flame-and-sound-sensors.md)
