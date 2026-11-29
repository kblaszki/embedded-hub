# Lekcja 11 — Czujniki magnetyczne: kontaktrony i czujniki Halla

| Pole | Wartość |
|------|---------|
| **Stage** | Inputs |
| **Etap (PL)** | Wejścia |
| **Status** | Ready |
| **Parts focus** | `reed-switch-mini`, `reed-switch-large`, `hall-switch`, `hall-magnetic`, `hall-linear`, `hall-analog` |

## Podgląd komponentów

| <img src="../../../inventory/images/reed-switch-mini.jpg" width="110" alt="reed-switch-mini" /> | <img src="../../../inventory/images/reed-switch-large.jpg" width="110" alt="reed-switch-large" /> | <img src="../../../inventory/images/hall-switch.jpg" width="110" alt="hall-switch" /> | <img src="../../../inventory/images/hall-magnetic.jpg" width="110" alt="hall-magnetic" /> | <img src="../../../inventory/images/hall-linear.jpg" width="110" alt="hall-linear" /> | <img src="../../../inventory/images/hall-analog.jpg" width="110" alt="hall-analog" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `reed-switch-mini` | `reed-switch-large` | `hall-switch` | `hall-magnetic` | `hall-linear` | `hall-analog` |

## Cel

Poznać wszystkie sześć czujników magnetycznych z inwentarza — kruche szklane kontaktrony oraz półprzewodnikowe czujniki Halla (cyfrowe i liniowe) — i zbudować miernik bliskości oraz siły pola magnetycznego na Arduino Uno z płynnym rozjaśnianiem diody LED.

## Kryteria sukcesu

- [ ] Rozróżniasz mechaniczne kontaktrony (`reed-switch-mini`, `reed-switch-large`), cyfrowe czujniki Halla (`hall-switch`, `hall-magnetic`) i liniowe analogowe (`hall-linear`, `hall-analog`).
- [ ] Wiesz, dlaczego czujniki Halla reagują na **konkretny biegun magnesu (N/S)**, podczas gdy kontaktron reaguje na oba.
- [ ] Zbliżenie magnesu zmienia stan `D2` (`DO`) i odchyla `A0` (`AO`) od ~`512`, płynnie rozjaśniając LED na `D9`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/reed-switch-mini.jpg" width="48" alt="reed-switch-mini" /> <img src="../../../inventory/images/reed-switch-large.jpg" width="48" alt="reed-switch-large" /> | 1 | Dowolny czujnik magnetyczny z Kit 02 | `reed-switch-mini`, `reed-switch-large`, `hall-switch`, `hall-magnetic`, `hall-linear` lub `hall-analog` |
| — | 1 | Mały magnes (np. z lodówki / neodymowy) | *(z domu)* |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | LED 5 mm + rezystor 220 Ω | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### Porównanie wszystkich 6 modułów magnetycznych (wszystkie na 5 V)

| `parts.yaml` id | Technologia | Wyjścia | Kluczowe zachowanie |
|-----------------|-------------|---------|---------------------|
| `reed-switch-mini` | Cienka szklana rurka z dwoma ferromagnetycznymi stykami | `S` (cyfrowe, 3-pin) | Zwiera się przy **obu** biegunach magnesu; **bardzo kruche szkło!** |
| `reed-switch-large` | Większy kontaktron + komparator LM393 + potencjometr | `DO` + `AO` (4-pin) | Większa czułość; próg regulowany niebieskim potencjometrem |
| `hall-switch` / `hall-magnetic` | Cyfrowy układ Halla (np. A3144 / KY-003) | `S` / `DO` (cyfrowe) | Brak ruchomych części; przełącza się ostro przy **jednym biegunie** magnesu |
| `hall-linear` / `hall-analog` | Liniowy układ Halla (np. 49E) + ew. LM393 | `AO` (+ `DO` na 4-pin) | W spoczynku daje **`~2,5 V` (`ADC ≈ 512`)**; rośnie ku `1023` przy jednym biegunie i spada ku `0` przy przeciwnym! |

- **Zaleta braku styków:** czujniki Halla mierzą nawet **tysiące obr./min** bez zużycia mechanicznego i bez drgań styków.

## Okablowanie

![Schemat: kontaktron / czujnik Halla (D2 i A0) z diodą LED PWM (D9)](../images/wiring/11-magnetic-hall-and-reed-sensors.jpg)

| Arduino Uno | Czujnik / Część | Uwagi |
|-------------|-----------------|-------|
| `5V` | Moduł `VCC` (`+`) | Zasilanie 5 V (~5–15 mA) |
| `GND` | Moduł `GND` (`−`) | Wspólna masa |
| `D2` | Moduł `DO` (lub `S` na 3-pinowych cyfrowych) | Cyfrowe wykrycie magnesu |
| `A0` | Moduł `AO` (lub `S` na 3-pinowym `hall-analog`) | Siła pola (`~512` bez magnesu) |
| `D9` (`~PWM`) | `220 Ω` → anoda LED (`+`) → `GND` | Rozjaśnia się ze wzrostem pola |

## Schemat ideowy

![Schemat ideowy — Lekcja 11 — Czujniki magnetyczne: kontaktrony i czujniki Halla](../images/schematics/pl/11-magnetic-hall-and-reed-sensors.png)

## Minimalny szkic (obsługuje moduły cyfrowe i liniowe)

```cpp
// Lesson 11 - Magnetic Reed / Digital Hall (D2) + Linear Hall (A0) -> PWM LED (D9)
constexpr uint8_t PIN_DO  = 2;
constexpr uint8_t PIN_AO  = A0;
constexpr uint8_t PIN_LED = 9;

// Set true for linear Hall sensors (AO connected); false for digital-only boards (DO only)
constexpr bool USE_ANALOG = true;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
  pinMode(PIN_LED, OUTPUT);
  Serial.println("Bring a magnet near the sensor (try flipping both poles)...");
}

void loop() {
  int dig = digitalRead(PIN_DO);

  if (USE_ANALOG) {
    int raw = analogRead(PIN_AO);          // ~512 with no magnet
    int strength = abs(raw - 512);         // 0 .. 512 regardless of N/S pole
    int pwm = constrain(map(strength, 15, 350, 0, 255), 0, 255);
    analogWrite(PIN_LED, pwm);

    Serial.print("AO="); Serial.print(raw);
    Serial.print("  |delta|="); Serial.print(strength);
    Serial.print("  DO="); Serial.println(dig);
  } else {
    bool detected = (dig == LOW); // Most reed/Hall DO pins are active-LOW
    analogWrite(PIN_LED, detected ? 255 : 0);
    Serial.print("Magnet DO="); Serial.println(detected ? "DETECTED" : "none");
  }
  delay(80);
}
```

## Częste błędy

- **Zły biegun magnesu przy czujniku Halla:** jeśli `hall-switch` lub `hall-magnetic` nie reaguje, obróć magnes na drugą stronę — unipolarne czujniki Halla wykrywają tylko jeden biegun.
- **Pęknięcie szklanej bańki kontaktronu:** nigdy nie zginaj nóżek tuż przy szkle w `reed-switch-mini` ani `reed-switch-large`.
- **Pływające `A0` przy 3-pinowym module cyfrowym:** ustaw `USE_ANALOG = false` dla modułów bez wyjścia `AO`.

## Weryfikacja

1. Bez magnesu: `AO ≈ 512` (liniowy) i LED zgaszona.
2. Zbliż jedną stronę magnesu → `AO` rośnie ponad `600` (lub spada poniżej `400` dla drugiego bieguna), a LED `D9` płynnie się rozjaśnia!
3. Na modułach cyfrowych (`USE_ANALOG = false`): LED zapala się wyraźnie w odległości 5–15 mm.

## Dalej

1. [12 — Czujnik dotyku i czujniki optyczne IR](12-touch-and-optical-ir-sensors.md) — wykrywanie dotyku, przeszkód i obrotów tarczy.

---

**Dostępne też:** [English](../en/11-magnetic-hall-and-reed-sensors.md)
