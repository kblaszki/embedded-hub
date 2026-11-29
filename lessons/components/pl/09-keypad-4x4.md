# Lekcja 09 — Klawiatura matrycowa membranowa 4×4

| Pole | Wartość |
|------|---------|
| **Stage** | Displays |
| **Etap (PL)** | Wyświetlacze |
| **Status** | Ready |
| **Parts focus** | `keypad-4x4` |

## Podgląd komponentów

| <img src="../../../inventory/images/keypad-4x4.jpg" width="110" alt="keypad-4x4" /> |
|:---:|
| `keypad-4x4` |

## Cel

Zrozumieć, jak pasywna klawiatura matrycowa 4×4 mieści 16 klawiszy na zaledwie 8 pinach (4 wiersze + 4 kolumny), podłączyć `keypad-4x4` do Arduino Uno i zbudować zamek szyfrowy PIN z zieloną i czerwoną diodą statusu.

## Kryteria sukcesu

- [ ] Wyjaśnisz, dlaczego matryca 4×4 wymaga 8 pinów (`4 + 4`) zamiast 16 oraz dlaczego **nie** podłącza się jej do `5V` ani `GND`.
- [ ] Potrafisz zainstalować i skonfigurować bibliotekę `Keypad` (`rowPins` i `colPins`).
- [ ] Wpisanie `1234` + `#` zapala zieloną LED (`D10`), a błędny kod zapala czerwoną LED (`D11`).

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/keypad-4x4.jpg" width="48" alt="keypad-4x4" /> | 1 | Klawiatura membranowa 4×4 | `keypad-4x4` |
| <img src="../../../inventory/images/led-5mm-green.jpg" width="48" alt="led-5mm-green" /> <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> | 2 | Diody LED 5 mm (zielona + czerwona) | `led-5mm-green`, `led-5mm-red` |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 2 | Rezystory 220 Ω | `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [03 — Przycisk + INPUT_PULLUP](03-button-input-pullup.md)

## Pojęcia

### Jak działa skanowanie matrycy
- `keypad-4x4` to czysto pasywna siatka 16 przełączników membranowych w układzie **4 wiersze (`R1–R4`) × 4 kolumny (`C1–C4`)**. Nie wymaga żadnego zasilania!
- Patrząc na przód klawiatury z taśmą w dół: **piny 1–4 (lewe 4)** to `R1, R2, R3, R4`; **piny 5–8 (prawe 4)** to `C1, C2, C3, C4`.
- Biblioteka **`Keypad`** wystawia po kolei `LOW` na jednym wierszu i czyta 4 kolumny z `INPUT_PULLUP`. Gdy wciśniesz klawisz na skrzyżowaniu `(wiersz r, kolumna c)`, kolumna `c` schodzi do `LOW`, jednoznacznie wskazując przycisk!

## Okablowanie

![Schemat: klawiatura matrycowa 4x4 (D2-D9) z diodami dostępu (D10-D11)](../images/wiring/09-keypad-4x4.jpg)

| Arduino Uno | `keypad-4x4` / Część | Uwagi |
|-------------|----------------------|-------|
| `D2, D3, D4, D5` | Piny taśmy `1, 2, 3, 4` (`R1–R4`) | 4 wiersze |
| `D6, D7, D8, D9` | Piny taśmy `5, 6, 7, 8` (`C1–C4`) | 4 kolumny |
| `D10` | `220 Ω` → zielona LED → `GND` | Dostęp przyznany |
| `D11` | `220 Ω` → czerwona LED → `GND` | Błędny PIN |

## Schemat ideowy

![Schemat ideowy — Lekcja 09 — Klawiatura matrycowa membranowa 4×4](../images/schematics/pl/09-keypad-4x4.png)

## Minimalny szkic (zamek na 4-cyfrowy PIN)

Zainstaluj bibliotekę **`Keypad`** (Mark Stanley, Alexander Brevig) w Menedżerze Bibliotek Arduino IDE.

```cpp
// Lesson 09 - 4x4 Matrix Keypad PIN lock (PIN = "1234", '#' = Enter, '*' = Clear)
#include <Keypad.h>

constexpr uint8_t GREEN_LED = 10;
constexpr uint8_t RED_LED   = 11;

const byte ROWS = 4, COLS = 4;
char keys[ROWS][COLS] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};
byte rowPins[ROWS] = {2, 3, 4, 5};
byte colPins[COLS] = {6, 7, 8, 9};

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, ROWS, COLS);
String entered = "";
const String SECRET_PIN = "1234";

void setup() {
  Serial.begin(9600);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  Serial.println("Enter 4-digit PIN then press # (* clears):");
}

void loop() {
  char k = keypad.getKey();
  if (!k) return;

  Serial.print("Key: "); Serial.println(k);
  if (k == '*') {
    entered = "";
    Serial.println("Cleared.");
  } else if (k == '#') {
    if (entered == SECRET_PIN) {
      Serial.println("ACCESS GRANTED");
      digitalWrite(GREEN_LED, HIGH); delay(1500); digitalWrite(GREEN_LED, LOW);
    } else {
      Serial.println("ACCESS DENIED");
      digitalWrite(RED_LED, HIGH); delay(1000); digitalWrite(RED_LED, LOW);
    }
    entered = "";
  } else if (entered.length() < 8) {
    entered += k;
  }
}
```

## Częste błędy

- Odwrotne podpięcie taśmy 8-pinowej (`1..8` na odwrót) → zamiast `1` pojawia się `D` lub `#`. Odwróć kolejność!
- Ostre zagięcie cienkiej taśmy membranowej → trwale przerywa napylone srebrne ścieżki.
- Podpięcie któregokolwiek pinu klawiatury do `5V` lub `GND` → zakłóca skanowanie lub robi zwarcie.

## Weryfikacja

1. Naciśnij po kolei wszystkie 16 klawiszy → Serial wypisuje dokładnie te same znaki.
2. Wpisz `1234#` → wypisuje `ACCESS GRANTED` i zapala zieloną LED (`D10`) na 1,5 s.
3. Wpisz `9999#` → wypisuje `ACCESS DENIED` i zapala czerwoną LED (`D11`) na 1 s.

## Dalej

1. [20 — Wyświetlacze I2C LCD 1602 i OLED](20-lcd1602-and-oled-i2c.md) — wyświetlanie `****` i komunikatów zamka.
2. [28 — Serwo SG90 i silnik krokowy](28-servo-sg90-and-stepper-28byj48.md) — otwieranie rygla serwem po wpisaniu PIN-u!

---

### Zobacz też

Opcjonalnie: [projects/09-keypad-door](../../../projects/09-keypad-door/).

---

**Dostępne też:** [English](../en/09-keypad-4x4.md)
