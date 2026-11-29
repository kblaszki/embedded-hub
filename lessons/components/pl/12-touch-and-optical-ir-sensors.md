# Lekcja 12 — Czujnik dotyku, transoptor szczelinowy i czujniki odbiciowe IR

| Pole | Wartość |
|------|---------|
| **Stage** | Inputs |
| **Etap (PL)** | Wejścia |
| **Status** | Ready |
| **Parts focus** | `touch-metal`, `optical-break`, `obstacle-ir`, `line-tracker-module` |

## Podgląd komponentów

| <img src="../../../inventory/images/touch-metal.jpg" width="110" alt="touch-metal" /> | <img src="../../../inventory/images/optical-break.jpg" width="110" alt="optical-break" /> | <img src="../../../inventory/images/obstacle-ir.jpg" width="110" alt="obstacle-ir" /> | <img src="../../../inventory/images/line-tracker-module.jpg" width="110" alt="line-tracker-module" /> |
|:---:|:---:|:---:|:---:|
| `touch-metal` | `optical-break` | `obstacle-ir` | `line-tracker-module` |

## Cel

Opanować cztery moduły z komparatorem LM393 — metalowy czujnik dotyku (`touch-metal`), transoptor szczelinowy (`optical-break`), czujnik przeszkód IR (`obstacle-ir`) oraz czujnik linii IR (`line-tracker-module`) — i zbudować licznik zdarzeń z diodą sygnalizacyjną na Arduino Uno.

## Kryteria sukcesu

- [ ] Rozumiesz, jak **komparator LM393 + niebieski potencjometr** ustawiają czysty próg przełączania na wyjściu `DO`.
- [ ] Potrafisz wyregulować potencjometr na module, obserwując jego wbudowaną diodę sygnałową.
- [ ] Wyzwolenie każdego z 4 modułów zapala diodę `D8` i zwiększa licznik zdarzeń w Serial Monitorze.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/touch-metal.jpg" width="48" alt="touch-metal" /> <img src="../../../inventory/images/optical-break.jpg" width="48" alt="optical-break" /> | 1 | Dowolny z 4 modułów dotyku/IR | `touch-metal`, `optical-break`, `obstacle-ir` lub `line-tracker-module` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | LED 5 mm + rezystor 220 Ω | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md)

## Pojęcia

### Jak działają wszystkie 4 moduły (zasilanie 5 V, pobór ~15–25 mA)

| `parts.yaml` id | Zasada działania | Piny | Uwagi i zastosowanie |
|-----------------|------------------|------|----------------------|
| `touch-metal` | Odsłonięta końcówka wykrywa pojemność/przydźwięk palca przez tranzystor + LM393 | `VCC`, `GND`, `DO`, `AO` | Pokręć potencjometrem aż dioda LED zgaśnie; dotknięcie palcem przełącza stan! |
| `optical-break` | Szczelina w kształcie litery U: dioda IR świeci prosto na fototranzystor | `VCC`, `GND`, `DO` (`S`) | Daje impuls za każdym razem, gdy kartka lub ząb **`encoder-disc-tt`** przerwie wiązkę! |
| `obstacle-ir` | Dioda IR i odbiornik skierowane **do przodu** (zasięg 2–30 cm) | `VCC`, `GND`, `OUT` (`DO`) | Zwykle active-LOW (`LOW` = przeszkoda); zasięg ustawiasz potencjometrem |
| `line-tracker-module` | Skierowany w dół TCRT5000 + LM393 (3 szt. w Kit 03) | `VCC`, `GND`, `DO` (+ ew. `AO`) | Odróżnia jasną podłogę (odbicie) od matowej czarnej taśmy (pochłanianie) |

## Okablowanie

![Schemat: czujnik dotyku / szczelinowy / IR na D2 z diodą LED na D8](../images/wiring/12-touch-and-optical-ir-sensors.jpg)

| Arduino Uno | Czujnik / Część | Uwagi |
|-------------|-----------------|-------|
| `5V` | Moduł `VCC` (`+`) | Zasilanie 5 V |
| `GND` | Moduł `GND` (`−`) | Wspólna masa |
| `D2` (`INT0`) | Moduł `DO` / `OUT` | Cyfrowe wyjście wyzwalające |
| `A0` *(opcjonalnie)* | Moduł `AO` (jeśli jest) | Surowy poziom analogowy (`0..1023`) |
| `D8` | `220 Ω` → anoda LED (`+`) → `GND` | Świeci podczas wyzwolenia |

## Schemat ideowy

![Schemat ideowy — Lekcja 12 — Czujnik dotyku, transoptor szczelinowy i czujniki odbiciowe IR](../images/schematics/pl/12-touch-and-optical-ir-sensors.png)

## Minimalny szkic (wskaźnik wyzwolenia + licznik impulsów)

```cpp
// Lesson 12 - Touch / Optical-Break / Obstacle-IR / Line-Tracker monitor & counter
constexpr uint8_t PIN_DO  = 2;
constexpr uint8_t PIN_LED = 8;

// Flip to false if your specific module outputs HIGH when triggered!
constexpr bool ACTIVE_LOW = true;

unsigned long triggerCount = 0;
bool prevActive = false;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT);
  pinMode(PIN_LED, OUTPUT);
  Serial.println("Ready! Trigger the sensor (touch tip / block slot / wave hand / black tape)...");
}

void loop() {
  int raw = digitalRead(PIN_DO);
  bool active = ACTIVE_LOW ? (raw == LOW) : (raw == HIGH);

  digitalWrite(PIN_LED, active ? HIGH : LOW);

  if (active && !prevActive) {
    triggerCount++;
    Serial.print("Event #");
    Serial.println(triggerCount);
    delay(30); // Short edge debounce
  }
  prevActive = active;
  delay(10);
}
```

## Częste błędy

- **Niewyregulowany niebieski potencjometr:** jeśli dioda na module świeci stale albo nigdy się nie zapala, kręć nim powoli aż znajdziesz próg przełączania.
- **Ostre słońce na `obstacle-ir` lub `line-tracker-module`:** promienie słoneczne zalewają fototranzystory IR 950 nm — testuj w pomieszczeniu!
- **Odwrotna polaryzacja `ACTIVE_LOW`:** `obstacle-ir` zwykle daje `LOW` na przeszkodę, ale klony `optical-break` i `touch-metal` często dają `HIGH`. Zmień `ACTIVE_LOW`, jeśli LED świeci odwrotnie!

## Weryfikacja

1. Stan spoczynku → LED na `D8` zgaszona.
2. Dotknij `touch-metal`, wsuń pasek papieru w szczelinę `optical-break`, machnij ręką przed `obstacle-ir` albo wsuń czarną taśmę pod `line-tracker-module` → LED `D8` zapala się, a `Event #` rośnie o +1!

## Dalej

1. [13 — Diody RGB i dwukolorowe](13-rgb-and-dual-color-leds.md) — mieszanie kolorów 3 kanałami PWM.
2. Połącz `optical-break` + `encoder-disc-tt` na robocie 4WD (zobacz [Kit 03 Lekcja 09](../../kit-03-4wd/pl/09-upgrades-and-expansions.md)).

---

**Dostępne też:** [English](../en/12-touch-and-optical-ir-sensors.md)
