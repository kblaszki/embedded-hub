# Lekcja 17 — Moduł lasera 650 nm i zdalne sterowanie podczerwienią (IR)

| Pole | Wartość |
|------|---------|
| **Stage** | Outputs |
| **Etap (PL)** | Wyjścia |
| **Status** | Ready |
| **Parts focus** | `laser-module`, `ir-transmitter`, `ir-receiver`, `ir-remote` |

## Podgląd komponentów

| <img src="../../../inventory/images/laser-module.jpg" width="110" alt="laser-module" /> | <img src="../../../inventory/images/ir-transmitter.jpg" width="110" alt="ir-transmitter" /> | <img src="../../../inventory/images/ir-receiver.jpg" width="110" alt="ir-receiver" /> | <img src="../../../inventory/images/ir-remote.jpg" width="110" alt="ir-remote" /> |
|:---:|:---:|:---:|:---:|
| `laser-module` | `ir-transmitter` | `ir-receiver` | `ir-remote` |

## Cel

Odczytywać przyciski pilota podczerwieni 38 kHz (`ir-remote` → `ir-receiver`), zrozumieć zasadę działania nadajnika 940 nm (`ir-transmitter`), bezpiecznie sterować diodą laserową 650 nm (`laser-module`) oraz zbudować na Arduino Uno przełącznik lasera/LED sterowany pilotem.

## Kryteria sukcesu

- [ ] Wiesz, dlaczego odbiornik `ir-receiver` (VS1838B/TSOP) reaguje wyłącznie na podczerwień **modulowaną 38 kHz** (dzięki czemu nie zakłóca go zwykła żarówka ani słońce).
- [ ] Każdy przycisk na `ir-remote` wypisuje swój kod hex `command` (protokół NEC) w Serial Monitorze (nowe API `IRremote` v4+).
- [ ] Naciskanie przycisków na pilocie płynnie włącza i wyłącza `laser-module` na `D9` (wycelowany bezpiecznie w matową kartkę/ścianę).

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/ir-receiver.jpg" width="48" alt="ir-receiver" /> | 1 | Moduł odbiornika IR 38 kHz | `ir-receiver` |
| <img src="../../../inventory/images/ir-remote.jpg" width="48" alt="ir-remote" /> | 1 | Pilot podczerwieni *(wyciągnij folię spod baterii!)* | `ir-remote` |
| <img src="../../../inventory/images/laser-module.jpg" width="48" alt="laser-module" /> | 1 | Moduł lasera czerwonego 650 nm (`S`, środek, `−`) | `laser-module` |
| <img src="../../../inventory/images/ir-transmitter.jpg" width="48" alt="ir-transmitter" /> | 1 | *(Opcjonalnie)* Moduł nadajnika IR | `ir-transmitter` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [01 — Płytka stykowa, LED i rezystor](01-breadboard-led-resistor.md)

## Pojęcia

### Cztery elementy optyczne z tej lekcji

| `parts.yaml` id | Piny / typ | Jak działa |
|-----------------|------------|------------|
| `ir-receiver` | 3 piny (`S`/OUT, `+`/5V, `−`/GND — **sprawdź nadruk!**) | Wbudowany filtr 38 kHz i demodulator. Podaje czyste impulsy cyfrowe na `D2`. |
| `ir-remote` | Pilot (bateria CR2025) | Wysyła ramki **NEC** (adres + 8-bitowy kod `command`, np. `0x45`, `0x1C`). |
| `laser-module` | 3 piny (`S` = +5V sygnał, środek = nieużywany, `−` = GND) | Dioda laserowa 650 nm (~25–30 mA z wbudowanym rezystorem SMD). `HIGH` = ON, `LOW` = OFF. |
| `ir-transmitter` | 3 piny (`S`, środek, `−`) | Dioda IR 940 nm — niewidoczna dla oka (widać ją jako fioletową kropkę w aparacie telefonu!). Wymaga `IrSender.begin(3)` (modulacja 38 kHz). |

- **Biblioteka (`IRremote` v4.x):** zainstaluj **IRremote** (autor: Armin Joachimsmeyer) z Library Managera. Wersja v4+ używa `IrReceiver.begin(PIN)` i `IrReceiver.decodedIRData.command` (stare przykłady z `results.value` nie działają już w v4!).

## Okablowanie

![Schemat: odbiornik IR na D2, laser 650 nm na D9 i opcjonalny nadajnik IR na D3](../images/wiring/17-laser-and-ir-remote.jpg)

| Arduino Uno | Moduł | Uwagi |
|-------------|-------|-------|
| `5V` | `ir-receiver` `VCC` (`+`) | Zawsze sprawdź kolejność `−` / `+` / `S` na PCB! |
| `GND` | `ir-receiver` `GND` (`−`) + `laser-module` `−` | Wspólna masa |
| `D2` | `ir-receiver` `S` / `OUT` | Wyjście zdekodowanych impulsów IR |
| `D9` | `laser-module` `S` | Włączanie lasera (możesz najpierw sprawdzić na zwykłej LED + 220 Ω!) |
| `D3` *(opcja)* | `ir-transmitter` `S` | Opcjonalne nadawanie 38 kHz |

## Schemat ideowy

![Schemat ideowy — Lekcja 17 — Moduł lasera 650 nm i zdalne sterowanie podczerwienią (IR)](../images/schematics/pl/17-laser-and-ir-remote.png)

## Minimalny szkic (pilot IR dekoduje kody i przełącza laser)

```cpp
// Lesson 17 - Decode ir-remote (D2) and toggle laser-module (D9)
// Requires Library Manager: "IRremote" (v4.x by Armin Joachimsmeyer)
#include <IRremote.hpp>

constexpr uint8_t IR_RX_PIN = 2;
constexpr uint8_t LASER_PIN = 9;

bool laserOn = false;

void setup() {
  Serial.begin(9600);
  pinMode(LASER_PIN, OUTPUT);
  digitalWrite(LASER_PIN, LOW);

  IrReceiver.begin(IR_RX_PIN, ENABLE_LED_FEEDBACK);
  Serial.println("Aim ir-remote at ir-receiver and press any key...");
}

void loop() {
  if (IrReceiver.decode()) {
    // Ignore repeat frames while holding a key down
    if (!(IrReceiver.decodedIRData.flags & IRDATA_FLAGS_IS_REPEAT)) {
      uint16_t cmd = IrReceiver.decodedIRData.command;
      Serial.print("IR Command = 0x");
      Serial.println(cmd, HEX);

      // Toggle laser on any valid non-zero command (or filter e.g. if (cmd == 0x1C))
      if (cmd != 0) {
        laserOn = !laserOn;
        digitalWrite(LASER_PIN, laserOn ? HIGH : LOW);
        Serial.println(laserOn ? "  -> LASER ON" : "  -> LASER OFF");
      }
    }
    IrReceiver.resume(); // Ready for next packet
  }
}
```

## Częste błędy

- **Odwrotne zasilanie `ir-receiver`:** płytki KY-022 i gołe czujniki VS1838B mają różną kolejność nóżek — pomylenie `5V` z `GND` błyskawicznie nagrzewa kopułkę!
- **Niewyciągnięta przezroczysta folia z pilota `ir-remote`:** bateria nie styka, dopóki jej nie usuniesz!
- **Brak `IrReceiver.resume()`:** bez tego odbiornik zdekoduje tylko pierwszy przycisk i zastygnie.

## Weryfikacja

1. Wyceluj `ir-remote` w `ir-receiver` i wciskaj przyciski `1`, `2`, `OK` → Serial Monitor wypisuje różne kody hex `Command`.
2. Każde wciśnięcie przełącza kropkę lasera na matowej kartce.
3. Pomysł: połącz `laser-module` z fotorezystorem `photoresistor` (Lekcja 21), aby zrobić laserową barierę alarmową!

## Dalej

1. [18 — Wyświetlacze 7-segmentowe (1- i 4-cyfrowe)](18-seven-segment-displays.md) — wyświetlanie cyfr bez monitora szeregowego.

---

### Bezpieczeństwo

**OCHRONA WZROKU:** Nigdy nie patrz bezpośrednio w wiązkę `laser-module`, nie celuj w oczy ludzi, zwierząt ani w lustra/błyszczące powierzchnie. Zawsze kieruj laser na matową kartkę lub ścianę.

### Zobacz też

Opcjonalnie: [projects/11-ir-stepper](../../../projects/11-ir-stepper/).

---

**Dostępne też:** [English](../en/17-laser-and-ir-remote.md)
