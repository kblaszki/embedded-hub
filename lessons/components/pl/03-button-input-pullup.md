# Lekcja 03 — Przycisk z INPUT_PULLUP

| Pole | Wartość |
|------|---------|
| **Stage** | Inputs |
| **Etap (PL)** | Wejścia |
| **Status** | Ready |
| **Parts focus** | `pushbutton-tactile`, `key-switch`, `INPUT_PULLUP`, wejście cyfrowe → wyjście LED |

## Podgląd komponentów

| <img src="../../../inventory/images/pushbutton-tactile.jpg" width="110" alt="pushbutton-tactile" /> | <img src="../../../inventory/images/key-switch.jpg" width="110" alt="key-switch" /> |
|:---:|:---:|
| `pushbutton-tactile` | `key-switch` |

## Cel

Podłączyć przycisk taktowy do masy, odczytać go wewnętrznym pull-upem Uno i sterować LED stanem przycisku. Zrozumieć, dlaczego active-LOW jest częste i co znaczy „odbijanie styków” (bounce).

## Kryteria sukcesu

- [ ] Podłączysz przycisk między pin cyfrowy a GND i włączysz `INPUT_PULLUP`.
- [ ] Wyjaśnisz, dlaczego niedociśnięty pin czyta HIGH, a wciśnięty LOW.
- [ ] Zapalisz LED podczas trzymania przycisku (albo zrobisz przełączanie — Twój wybór) przez `digitalRead` / `digitalWrite`.
- [ ] Opiszesz bounce jednym zdaniem i użyjesz prostego debounce na `delay` albo zanotujesz, że lepsze rozwiązanie będzie w późniejszej lekcji.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/usb-cable-uno.jpg" width="48" alt="usb-cable-uno" /> | 1 | Kabel USB | `usb-cable-uno` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Płytka stykowa | `breadboard` |
| <img src="../../../inventory/images/pushbutton-tactile.jpg" width="48" alt="pushbutton-tactile" /> | 1 | Przycisk taktowy | `pushbutton-tactile` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> | 1 | LED 5 mm | `led-5mm` (lub wariant koloru) |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Rezystor 220 Ω | `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | kilka | Przewody | `jumper-wires` |

Opcjonalnie: `button-cap-yellow` dla wygody.

## Wymagania wstępne

- [01 — Płytka stykowa, LED, rezystor](01-breadboard-led-resistor.md)
- [02 — Miganie wyjścia cyfrowego](02-digital-output-blink.md)

## Pojęcia

### INPUT_PULLUP (active-LOW)

- `pinMode(pin, INPUT_PULLUP)` podłącza wewnętrzny rezystor od pinu do VCC.
- **Nie wciśnięty:** pin „ciągnie się” do HIGH.
- **Wciśnięty** (pin zwarty do GND): odczyt LOW.
- W tej lekcji **nie** potrzebujesz zewnętrznego pull-upu 10 kΩ (`resistor-10k` zostaw na inne układy).

Unikaj samego `INPUT` na pływającym pinie — odczyty to losowy szum.

### Debounce

Styki mechaniczne „brzęczą” przez kilka milisekund przy wciśnięciu/puszczeniu. Jedno naciśnięcie może wyglądać jak wiele zboczy. Na tę lekcję wystarczy krótki `delay` po wykryciu zmiany. Porządny nieblokujący debounce — w późniejszej lekcji Wejść.

## Okablowanie

![Schemat: przycisk taktowy i key-switch z INPUT_PULLUP](../images/wiring/03-button-input-pullup.jpg)

| MCU | Część | Uwagi |
|-----|-------|-------|
| D2 | Jedna strona przycisku | Pin odczytu |
| Druga strona przycisku | GND | Obwód zamyka się przy wciśnięciu |
| D8 | → 220 Ω → anoda LED | Wskaźnik |
| Katoda LED | GND | |

Przyciski taktowe często „przeskakują” przez rów breadboardu; sprawdź ciągłość metrem albo Serialem, jeśli coś nie gra.

## Schemat ideowy

![Schemat ideowy — Lekcja 03 — Przycisk z INPUT_PULLUP](../images/schematics/pl/03-button-input-pullup.png)

## Minimalny szkic

```cpp
// Lesson 03 — button (INPUT_PULLUP) lights LED while pressed.

constexpr uint8_t BTN_PIN = 2;
constexpr uint8_t LED_PIN = 8;

void setup() {
  pinMode(BTN_PIN, INPUT_PULLUP);
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);
}

void loop() {
  // Pressed → LOW with INPUT_PULLUP
  const bool pressed = digitalRead(BTN_PIN) == LOW;
  digitalWrite(LED_PIN, pressed ? HIGH : LOW);

  // Crude debounce / noise settling when you later add edge detection:
  // delay(20);
}
```

**Wyzwanie (opcjonalnie):** na każdym zboczu wciśnięcia przełącz LED; po zboczu daj `delay(50)`, żeby zignorować bounce.

## Częste błędy

- Oczekiwanie HIGH przy wciśnięciu — przy pull-upie jest odwrotnie (active-LOW).
- Przycisk do 5 V zamiast GND przy `INPUT_PULLUP` — ryzyko zwarcia, jeśli pin kiedyś ustawisz jako OUTPUT HIGH; trzymaj się pin→GND.
- Pływające wejście (`INPUT` bez pull-upu) — LED miga bez dotyku.
- Złe nóżki przycisku (zawsze zwarte / zawsze otwarte) — obróć przycisk o 90° na breadboardzie.

## Weryfikacja

1. Bez wciśnięcia: LED zgaszona; opcjonalnie `Serial.println(digitalRead(BTN_PIN))` pokazuje `1`.
2. Trzymasz przycisk: LED świeci; Serial pokazuje `0`.
3. Szybkie stuknięcia przy toggle: możliwe podwójne przełączenia — to bounce; zanotuj na przyszłą lekcję.

## Dalej

1. Wejście analogowe z `potentiometer` (`analogRead`) — ściemnianie LED przez PWM.
2. Czujniki cyfrowe też z pull-upami (tilt, reed, wiele pinów DO modułów).
3. Przycisk + wyświetlacz lub wybór trybu w robocie (Integration).

---

### Pomysły na kombinacje

| Part id | Pomysł |
|---------|--------|
| `potentiometer` | Przycisk „uzbraja”, pot ustawia próg |
| `buzzer-active` | Piszczy podczas trzymania |
| `rgb-led-cc` | Przycisk cykuje kolory (najpierw lekcja PWM) |

### Wskazówki pod projekty końcowe

Przyciski trybu, krańcówki i zderzaki w robotach zaczynają od niezawodnego odczytu cyfrowego z pull-upem i debounce.

### Zobacz też

Opcjonalnie: [projects/01-led-buttons](../../../projects/01-led-buttons/) — bogatsze dema przycisków w drzewie projektów.

---

**Dostępne też:** [English](../en/03-button-input-pullup.md)
