# Lekcja 10 — Czujniki przechyłu, wibracji, stuknięć, uderzeń i Magic Light Cup

| Pole | Wartość |
|------|---------|
| **Stage** | Inputs |
| **Etap (PL)** | Wejścia |
| **Status** | Ready |
| **Parts focus** | `tilt-switch`, `magic-light-cup`, `vibration-switch`, `knock-sensor`, `impact-sensor` |

## Podgląd komponentów

| <img src="../../../inventory/images/tilt-switch.jpg" width="110" alt="tilt-switch" /> | <img src="../../../inventory/images/magic-light-cup.jpg" width="110" alt="magic-light-cup" /> | <img src="../../../inventory/images/vibration-switch.jpg" width="110" alt="vibration-switch" /> | <img src="../../../inventory/images/knock-sensor.jpg" width="110" alt="knock-sensor" /> | <img src="../../../inventory/images/impact-sensor.jpg" width="110" alt="impact-sensor" /> |
|:---:|:---:|:---:|:---:|:---:|
| `tilt-switch` | `magic-light-cup` | `vibration-switch` | `knock-sensor` | `impact-sensor` |

## Cel

Poznać budowę pięciu mechanicznych czujników ruchu i wstrząsów z inwentarza (kulka toczna, sprężynka, krańcówka wstrząsowa), wyłapywać ultrakrótkie impulsy 1–5 ms przez przerwanie sprzętowe Arduino Uno na `D2` i uruchamiać zatrzaskiwany alarm LED + buzzer.

## Kryteria sukcesu

- [ ] Odróżniasz czujniki stanu stałego (`tilt-switch`, `magic-light-cup`) od czujników krótkiego impulsu (`vibration-switch`, `knock-sensor`, `impact-sensor`).
- [ ] Rozumiesz, dlaczego przerwanie na `D2` (`INT0`) łapie szybkie stuknięcia, które pętla z `delay()` by przegapiła.
- [ ] Przechylenie lub stuknięcie modułu włącza 2-sekundowy alarm LED (`D8`) i krótki sygnał buzzera (`D9`).

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/tilt-switch.jpg" width="48" alt="tilt-switch" /> <img src="../../../inventory/images/vibration-switch.jpg" width="48" alt="vibration-switch" /> | 1 | Dowolny z 5 modułów ruchu/wstrząsów | `tilt-switch`, `vibration-switch`, `knock-sensor`, `impact-sensor` lub `magic-light-cup` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | LED 5 mm + rezystor 220 Ω | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/buzzer-active.jpg" width="48" alt="buzzer-active" /> | 1 | Aktywny buzzer (opcjonalnie) | `buzzer-active` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md)

## Pojęcia

### Jak działa każdy z 5 modułów (wszystkie pracują na 5 V)

| `parts.yaml` id | Mechanizm w środku | Zachowanie wyjścia | Typowe użycie |
|-----------------|--------------------|--------------------|---------------|
| `tilt-switch` | Mała metalowa kulka w tulejce | Stały stan `LOW` lub `HIGH` zależnie od kąta | Wyłącznik przy wywrotce robota, otwarcie pokrywy |
| `magic-light-cup` | Czujnik przechyłu **+ dioda LED** na jednej płytce (4 piny: `G`, `+`, `S`, `L`) | Czytasz `S`, sterujesz `L` przez PWM (efekt „przelewania światła”) | Interaktywny ściemniacz na przechył |
| `vibration-switch` | Sprężynka wokół środkowego bolca (klasa SW-18015 / KY-002) | Krótki impuls `LOW` 1–5 ms przy potrząśnięciu | Alarm antywstrząsowy |
| `knock-sensor` | Sprężynka lub element uderzeniowy (klasa KY-031) | Ultrakrótki impuls `LOW` przy ostrym puknięciu | Zamek na sekretne pukanie |
| `impact-sensor` | Mechaniczny styk / krańcówka uderzeniowa | Czysty sygnał cyfrowy po zderzeniu | Zderzak robota |

- **Pułapka kolejności pinów w modułach KY:** wiele 3-pinowych płytek z Kit 02 ma układ **`S` / `(środek)` / `−`** — **środkowy pin to `+5V`**, NIE sygnał! Zawsze czytaj nadruk (`S`, `+`, `−` lub `DO`, `VCC`, `GND`).

## Okablowanie

![Schemat: alarm przechyłu / wibracji / stuknięcia na D2 z LED (D8) i buzzerem (D9)](../images/wiring/10-motion-shock-tilt-switches.svg)

| Arduino Uno | Czujnik / Wyjście | Uwagi |
|-------------|-------------------|-------|
| `5V` | Czujnik `+` / `VCC` | Zasilanie 5 V |
| `GND` | Czujnik `−` / `GND` | Wspólna masa |
| `D2` (`INT0`) | Czujnik `S` / `DO` | Przerwanie sprzętowe łapie impulsy 1 ms! |
| `D8` | `220 Ω` → anoda LED (`+`) → `GND` | Świeci 2 s po wykryciu |
| `D9` | `buzzer-active` `+` (i `−` → `GND`) | Opcjonalny krótki sygnał 200 ms |

## Schemat ideowy

![Schemat ideowy — Lekcja 10 — Czujniki przechyłu, wibracji, stuknięć, uderzeń i Magic Light Cup](../images/schematics/pl/10-motion-shock-tilt-switches.png)

## Minimalny szkic (alarm wstrząsowy/przechyłu na przerwaniu)

```cpp
// Lesson 10 - Interrupt-driven Tilt / Vibration / Knock / Impact alarm
constexpr uint8_t SENSOR_PIN = 2; // INT0 catches ultra-short 1-5 ms shock pulses
constexpr uint8_t LED_PIN    = 8;
constexpr uint8_t BUZZER_PIN = 9;

volatile bool triggered = false;

void onMotionPulse() {
  triggered = true;
}

void setup() {
  Serial.begin(9600);
  pinMode(SENSOR_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  // Trigger on any state change (works for both active-LOW and active-HIGH clones)
  attachInterrupt(digitalPinToInterrupt(SENSOR_PIN), onMotionPulse, CHANGE);
  Serial.println("Motion/shock alarm armed. Tilt or tap the sensor...");
}

void loop() {
  if (triggered) {
    Serial.println("ALERT: Motion / shock detected!");
    digitalWrite(LED_PIN, HIGH);
    digitalWrite(BUZZER_PIN, HIGH);
    delay(200);
    digitalWrite(BUZZER_PIN, LOW);
    delay(1800); // Keep LED lit 2 s total
    digitalWrite(LED_PIN, LOW);

    // Clear flag after latch window so switch chatter does not re-trigger instantly
    triggered = false;
  }
}
```

## Częste błędy

- Odczytywanie `knock-sensor` lub `vibration-switch` w wolnej pętli z `delay(200)` → przegapia 90% stuknięć! Zawsze używaj przerwania (`D2`/`D3`).
- Odwrócenie `+` i `−` na 3-pinowych płytkach KY (zakładając błędnie, że środek to sygnał).
- Zbyt delikatne poruszanie `knock-sensor` — czujniki sprężynowe wymagają wyraźnego stuknięcia w biurko lub obudowę.

## Weryfikacja

1. Czujnik leży spokojnie na stole → LED zgaszona, cisza w Serial Monitorze.
2. Przechyl (`tilt-switch` / `magic-light-cup`) lub stuknij w biurko (`knock-sensor` / `vibration-switch` / `impact-sensor`) → Serial wypisuje `ALERT`, buzzer piszczy 200 ms, LED świeci 2 s.

## Dalej

1. [11 — Czujniki magnetyczne Halla i kontaktrony](11-magnetic-hall-and-reed-sensors.md) — bezstykowe wykrywanie magnesu.
2. [26 — Żyroskop 6-osiowy MPU6050](26-gyro-mpu6050-i2c.md) — dokładny pomiar kąta w stopniach.

---

### Zobacz też

Opcjonalnie: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/).

---

**Dostępne też:** [English](../en/10-motion-shock-tilt-switches.md)
