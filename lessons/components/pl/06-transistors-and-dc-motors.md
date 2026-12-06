# Lekcja 06 — Tranzystory NPN/PNP (S8050/S8550), silnik DC 130 i wiatrak

| Pole | Wartość |
|------|---------|
| **Stage** | Outputs |
| **Etap (PL)** | Wyjścia |
| **Status** | Ready |
| **Parts focus** | `transistor-s8050`, `transistor-s8550`, `resistor-1k`, `dc-motor-130`, `fan-dc-small` |

## Podgląd komponentów

| <img src="../../../inventory/images/transistor-s8050.jpg" width="110" alt="transistor-s8050" /> | <img src="../../../inventory/images/transistor-s8550.jpg" width="110" alt="transistor-s8550" /> | <img src="../../../inventory/images/resistor-1k.jpg" width="110" alt="resistor-1k" /> | <img src="../../../inventory/images/dc-motor-130.jpg" width="110" alt="dc-motor-130" /> | <img src="../../../inventory/images/fan-dc-small.jpg" width="110" alt="fan-dc-small" /> |
|:---:|:---:|:---:|:---:|:---:|
| `transistor-s8050` | `transistor-s8550` | `resistor-1k` | `dc-motor-130` | `fan-dc-small` |

## Cel

Zrozumieć, jak tranzystor bipolarny (BJT) wzmacnia malutki sygnał ~4 mA z pinu Arduino, aby bezpiecznie załączać silnik DC lub wiatrak (200–600 mA), odróżnić NPN (`transistor-s8050`) od PNP (`transistor-s8550`) oraz zbudować regulator obrotów PWM na Arduino Uno.

## Kryteria sukcesu

- [ ] Wyjaśnisz, dlaczego pin Uno (limit 20 mA) potrzebuje tranzystora do napędzania `dc-motor-130` lub `fan-dc-small`.
- [ ] Rozpoznajesz Emiter (`E`), Bazę (`B`) i Kolektor (`C`) w obudowie TO-92 i wiesz, dlaczego `resistor-1k` chroni Bazę.
- [ ] Potrafisz płynnie rozpędzać `fan-dc-small` lub `dc-motor-130` sygnałem PWM na `D5` przez klucz dolny na `transistor-s8050`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/breadboard-power.jpg" width="48" alt="breadboard-power" /> | 1 | Płytka stykowa + zewnętrzne 5 V | `breadboard`, `breadboard-power` |
| <img src="../../../inventory/images/transistor-s8050.jpg" width="48" alt="transistor-s8050" /> | 1 | Tranzystor NPN (S8050) | `transistor-s8050` |
| <img src="../../../inventory/images/resistor-1k.jpg" width="48" alt="resistor-1k" /> | 1 | Rezystor bazowy 1 kΩ | `resistor-1k` |
| <img src="../../../inventory/images/dc-motor-130.jpg" width="48" alt="dc-motor-130" /> <img src="../../../inventory/images/fan-dc-small.jpg" width="48" alt="fan-dc-small" /> | 1 | Silnik DC 130 lub mały wiatrak DC | `dc-motor-130` lub `fan-dc-small` |
| <img src="../../../inventory/images/transistor-s8550.jpg" width="48" alt="transistor-s8550" /> | 1 | (Dla porównania) Tranzystor PNP (S8550) | `transistor-s8550` |
| <img src="../../../inventory/images/potentiometer.jpg" width="48" alt="potentiometer" /> | 1 | (Opcjonalnie) Potencjometr do obrotów | `potentiometer` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | kilka | Przewody | `jumper-wires` |

## Wymagania wstępne

- [04 — Moduły zasilania i przetwornica MP1584](04-power-boards-and-buck.md)
- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### 1. NPN (`transistor-s8050`) vs PNP (`transistor-s8550`)
Oba to tranzystory bipolarne w obudowie TO-92 o prądzie kolektora do ~500–700 mA (w sam raz dla małego wiatraka 5 V i silnika 130 bez ciężkiego obciążenia):
- **S8050 (NPN — klucz dolny, najwygodniejszy dla Arduino):**
  - Emiter (`E`) → `GND`; obciążenie między **`+5V`** a Kolektorem (`C`).
  - Podanie **`HIGH` (5 V)** przez `1 kΩ` na Bazę (`B`) daje ~4,3 mA prądu bazy (`(5,0 − 0,7) / 1000`), otwierając ścieżkę Kolektor–Emiter dla prądu silnika do ~500 mA!
  - Podanie **`LOW` (0 V)** wyłącza silnik.
- **S8550 (PNP — komplementarny klucz górny):**
  - Emiter (`E`) → **`+5V`**; obciążenie między Kolektorem (`C`) a `GND`.
  - Załącza się przy stanie **`LOW`** na Bazie (0 V przez `1 kΩ`) i wyłącza przy `+5V`. (Stosuj tylko gdy napięcie zasilania obciążenia jest równe logice MCU, czyli 5 V na Uno!).
- **Układ nóżek (patrząc na płaską stronę TO-92, nóżki w dół):** standardowy S8050 / S8550 to **`E – B – C`** od lewej do prawej.

### 2. Silnik szczotkowy (`dc-motor-130`) i wiatrak (`fan-dc-small`)
- **Wejścia:** 2 przewody (`3–6 V DC`). Jeden tranzystor daje regulację obrotów w **jedną stronę**; zmiana kierunku wymaga mostka H (zobacz [Lekcję 29](29-l298n-tt-motors-and-shield.md)).
- **Przepięcia indukcyjne:** cewki silnika generują impulsy odwrotnego napięcia przy wyłączaniu — jeśli masz diodę prostowniczą (np. 1N4007, spoza `parts.yaml`), wepnij ją zaporowo równolegle do silnika (pasek katody do `+5V`), by chronić tranzystor!

## Okablowanie

![Schemat: tranzystor NPN S8050 sterujący silnikiem DC 130 / wiatrakiem](../images/wiring/06-transistors-and-dc-motors.svg)

| Węzeł | Połączenie | Uwagi |
|-------|------------|-------|
| Uno `D5` (`~PWM`) | `1 kΩ` (`resistor-1k`) → **Baza (B)** `S8050` | Ogranicza prąd bazy do ~4,3 mA |
| **Emiter (E)** `S8050` | `GND` breadboardu **oraz** Uno `GND` | Wspólna masa obowiązkowa |
| **Kolektor (C)** `S8050` | Przewód `−` silnika / wiatraka | Przełączana masa |
| Zewnętrzne `5V` (`breadboard-power`) | Przewód `+` silnika / wiatraka | Chroni USB przed resetem przy starcie |
| (Opcjonalnie) ślizgacz `potentiometer` | Uno `A0` (`5V` i `GND` na skrajnych) | Ręczna regulacja obrotów |

## Schemat ideowy

![Schemat ideowy — Lekcja 06 — Tranzystory NPN/PNP (S8050/S8550), silnik DC 130 i wiatrak](../images/schematics/pl/06-transistors-and-dc-motors.png)

## Minimalny szkic (płynne rozpędzanie PWM)

```cpp
// Lesson 06 - Control dc-motor-130 or fan-dc-small speed via S8050 NPN on D5
constexpr uint8_t MOTOR_PIN = 5; // Hardware PWM pin

void setup() {
  Serial.begin(9600);
  pinMode(MOTOR_PIN, OUTPUT);
  analogWrite(MOTOR_PIN, 0);
}

void loop() {
  // Ramp up smoothly from 100 (startup threshold) to 255
  Serial.println("Spinning up...");
  for (int pwm = 100; pwm <= 255; pwm += 5) {
    analogWrite(MOTOR_PIN, pwm);
    delay(60);
  }
  delay(1500);

  // Stop for 2 seconds
  Serial.println("Stopped.");
  analogWrite(MOTOR_PIN, 0);
  delay(2000);
}
```

## Częste błędy

- **Brak rezystora `1 kΩ` na Bazie:** zwiera pin `D5` przez złącze B–E (~0,7 V) prosto do masy → grozi spaleniem pinu `D5` i tranzystora!
- **Zamiana Emitera z Kolektorem (`E` ↔ `C`):** silnik ledwo się kręci, a tranzystor momentalnie parzy. Obróć TO-92 o 180°.
- **Zasilanie silnika z pinu `5V` Uno na słabym USB:** Uno resetuje się przy każdym starcie silnika. Użyj `breadboard-power` ze wspólnym `GND`.

## Weryfikacja

1. Trzymaj palce z dala od łopatek `fan-dc-small`!
2. Silnik płynnie przyspiesza do maksimum, pracuje 1,5 s i zatrzymuje się na 2 s.
3. Sprawdź palcem `transistor-s8050`: lekko ciepły jest OK; parzący oznacza złą polaryzację nóżek albo zablokowany wał.

## Dalej

1. [15 — Przekaźnik 1-kanałowy](15-relay-1ch-switching.md) — przełączanie odizolowanych obwodów.
2. [29 — Mostek H L298N i silniki TT](29-l298n-tt-motors-and-shield.md) — jazda w obu kierunkach.

---

### Bezpieczeństwo

Nie blokuj ręką wału `dc-motor-130` pod napięciem (prąd zatrzymania przekracza limit ~700 mA tranzystora S8050!). Trzymaj luźne przewody z dala od śmigła.

---

**Dostępne też:** [English](../en/06-transistors-and-dc-motors.md)
