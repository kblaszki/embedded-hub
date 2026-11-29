# Lekcja 09 — Rozbudowa i ulepszenia pojazdu (z części, które już masz!)

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/09-upgrades-and-expansions.md)

## Cel

Wyjść poza możliwości bazowego zestawu 4WD z AliExpress, dokładając konkretne ulepszenia **wyłącznie z części, które już posiadasz w [inventory/parts.yaml](../../../inventory/parts.yaml)** (z Kit 01, Kit 02 i Kit 04) — i wpinając je prosto w wolne, bezkonfliktowe piny zarezerwowane od Lekcji 00!

## Kryteria sukcesu

- [ ] Rozumiesz główne ograniczenia fabrycznego zestawu 4WD (przysiadanie 4×AA, strata ~2 V na L298N, brak sprzężenia zwrotnego kół, pojedyncza wiązka sonaru) oraz wiesz, które ulepszenie usuwa każde z nich.
- [ ] Wiesz, jak bezpiecznie ustawić przetwornicę `buck-mp1584` multimetrem na dokładnie **5,00 V**, zanim podepniesz Arduino lub serwo.
- [ ] Potrafisz dołożyć pilota IR, enkodery kół, żyroskop MPU6050, ekran LCD I2C, klakson/LED lub sterowanie Wi-Fi na `esp32-devkit` bez rozwalania istniejącego okablowania.

## Mapa ulepszeń (wszystkie części obecne w `inventory/parts.yaml`)

![Mapa rozbudowy pojazdu 4WD z wykorzystaniem posiadanych części](../images/pl/09-upgrade-architecture.svg)

| Priorytet | Ulepszenie | Posiadane `parts.yaml` id | Używane piny | Jaki problem rozwiązuje |
|-----------|------------|---------------------------|--------------|-------------------------|
| **1 (Najważniejsze)** | **Stabilne zasilanie dwutorowe** | `buck-mp1584` (Kit 02) *(+ opcjonalnie pakiet 2S Li-ion / 6×AA)* lub `battery-snap-9v` (Kit 01) | L298N `VMS` + niebieski terminal (`SEL` zdjęta) | Eliminuje resety od SG90/silników i przywraca pełny moment obrotowy 5–6 V |
| **2 (Najwięcej frajdy)** | **Pilot IR + przełącznik trybów** | `ir-receiver`, `ir-remote` (Kit 01 / 04) | **`D2`** (`INT0`) | Ręczna jazda z pilota + przełączanie trybów: Ręczny / Przeszkody / Linia |
| **3 (Poziom PRO)** | **Enkodery prędkości i odometria** | `encoder-disc-tt` (Kit 03) + `optical-break` (Kit 02) | **`D2`** / **`D3`** (`INT0` / `INT1`) | Pomiar realnego dystansu (cm) i wyrównywanie obrotów Lewa/Prawa |
| **4 (Poziom PRO)** | **Żyroskop: jazda jak po sznurku i 90°** | `gyro-module` (MPU6050, Kit 02) | **`A4`/`A5`** (blok `IIC`) | Koryguje znoszenie na bieżąco i robi precyzyjne skręty 90°/180° |
| **5 (Wygoda)** | **Ekran telemetrii na pokładzie** | `lcd1602-i2c` (Kit 01) *(lub `lcd128x32-i2c` z uwagą na 3,3 V)* | **`A4`/`A5`** (wspólna magistrala `IIC`!) | Podgląd trybu, cm z sonaru, stanów IR i PWM bez kabla USB |
| **6 (Proste)** | **Klakson, światła i hamowanie** | `buzzer-active` / `buzzer-passive-small`, `led-5mm-red` / `yellow` / `green` / `blue`, `resistor-220` | **`A3`** (buzzer), **`D13`** (LED) | Sygnał cofania/przeszkody + diody trybu i hamowania |
| **7 (Bezpieczeństwo)** | **Ochrona przed krawędzią stołu i wywrotką** | `obstacle-ir` (Kit 02), `tilt-switch` (Kit 01/02/04) | **`A3`** lub **`D2`** | Hamuje przed schodami/krawędzią stołu; odcina silniki po podniesieniu |
| **8 (Next-Gen)** | **Sterowanie Wi-Fi z telefonu** | `esp32-devkit` (Kit 04) | Blok **`COM`** (`D0`/`D1`) lub wymiana MCU | Jazda ze strony WWW w telefonie + telemetria (uwaga na logikę 3,3 V!) |

---

## Ulepszenie 1 — Pancerne zasilanie (największa różnica w jakości jazdy!)

Jeśli masz zrobić **tylko jedną** modyfikację, zrób zasilanie! Pamiętasz z Lekcji 00: 4×AA (~6,0 V) minus spadek ~2,0 V na L298N daje silnikom zaledwie ~4 V, a jednocześnie 6 V to za mało dla wejścia `VIN` w Uno (wymaga ≥7 V).

### Opcja A (Zero zakupów — działa od razu!)
- Zostaw `battery-holder-4aa` wyłącznie na zaciskach `VMS`/`GND` modułu L298N (tylko silniki).
- Zasil `arduino-uno-r3` przez okrągłe gniazdo DC baterią 9 V za pomocą `battery-snap-9v` (z Kit 01).
- Zachowaj **wspólną masę `GND`** między L298N a pinem `G` shielda, a na Sensor Shield V5 zostaw **zworkę `SEL` założoną** i pusty niebieski terminal.

### Opcja B (Jedna bateria + przetwornica `buck-mp1584` z Kit 02)
Gdy kiedyś dołożysz pakiet o wyższym napięciu (np. **2S 7,4 V Li-ion** albo **koszyk 6×AA = 9 V** — jeszcze nie ma go w `parts.yaml`, możesz dodać do listy życzeń):
1. Podaj 7,4–9 V bezpośrednio na **L298N `VMS`/`GND`** → po spadku ~2 V silniki TT dostają równe **5,5–6,5 V** (ogromny skok momentu obrotowego!).
2. Podaj to samo 7,4–9 V na wejście przetwornicy `buck-mp1584` (`IN+`/`IN−`).
3. **KRYTYCZNE — Wyreguluj multimetrem PRZED podłączeniem czegokolwiek:** kręć śrubką potencjometru na `buck-mp1584`, aż wyjście `OUT+` pokaże dokładnie **`5,00 V`** (fabrycznie przetwornice często mają ustawione 9 V+!).
4. **Zdejmij zworkę `SEL`** na `sensor-shield-v5` i podłącz `5,00 V` z `buck-mp1584` do **niebieskiego złącza śrubowego (`VCC`/`GND`)**. Teraz `servo-sg90`, `ultrasonic-hcsr04` i czujniki IR dostają czyste **5,00 V do 1,5–2 A**, w pełni odizolowane od stabilizatora Uno!
5. Podaj 7,4–9 V także na gniazdo DC / `VIN` Uno (bezpieczne wejście stabilizatora), zachowując wspólną masę `GND`.

---

## Ulepszenie 2 — Sterowanie pilotem IR i przełącznik trybów (`ir-receiver` + `ir-remote`)

Wepnij `ir-receiver` (z Kit 01/02/04) prosto w kolumnę **`D2`** (`G–V–S`) na Sensor Shield V5!
- **Biblioteka:** zainstaluj **`IRremote`** (autor: Armin Joachimsmeyer) w Menedżerze Bibliotek Arduino IDE.
- **Jak to zrobić:**
  1. Uruchom najpierw przykład `SimpleReceiver` z biblioteki `IRremote` na pinie `D2` i naciśnij `GÓRA`, `DÓŁ`, `LEWO`, `PRAWO`, `OK`, `1`, `2`, `3` na swoim pilocie `ir-remote`, aby spisać szesnastkowe kody `command`.
  2. Zdefiniuj prosty przełącznik `enum Mode { MODE_MANUAL, MODE_OBSTACLE, MODE_LINE };`:
     - Klawisz **`1`**: Jazda ręczna z pilota (`GÓRA`/`DÓŁ`/`LEWO`/`PRAWO`/`OK` = stop)
     - Klawisz **`2`**: Autonomiczne omijanie przeszkód (Lekcja 07)
     - Klawisz **`3`**: Autonomiczne śledzenie linii (Lekcja 08)
- **A co z konfliktami timerów?** `IRremote` na Uno domyślnie używa **Timer2** (wyłącza PWM na `D3`/`D11`) — dzięki naszej mapie pinów **PWM silników (`D5`/`D6` na Timer0)** oraz **serwo (`D9` na Timer1)** nadal działają bez żadnego konfliktu!

---

## Ulepszenie 3 — Enkodery prędkości i odometria (`encoder-disc-tt` + `optical-break`)

W zestawie Kit 03 dostałeś 4 czarne tarcze `encoder-disc-tt`! Aby je odczytywać, załóż tarczę na wewnętrzny wał tylnego silnika TT i zamocuj transoptor szczelinowy `optical-break` (z Kit 02) tak, by tarcza obracała się bez ocierania w szczelinie czujnika.
- **Okablowanie:** `optical-break` `VCC` → `V` (5 V), `GND` → `G`, `DO` → **`D2` (`INT0`)** (a przy drugim czujniku dla prawej strony → **`D3` (`INT1`)**).
- **Matematyka dla tarczy 20-szczelinowej i koła 65 mm:**
  - Obwód koła \( C = \pi \times 6{,}5\text{ cm} \approx 20{,}4\text{ cm} \).
  - Jeden impuls = \( 20{,}4 / 20 \approx 1{,}02\text{ cm} \) przejechanej drogi!
- **Minimalny fragment zliczający impulsy na przerwaniu sprzętowym:**

```cpp
// Upgrade 03 snippet - Hardware interrupt encoder pulse counter on D2 (INT0)
volatile unsigned long leftTicks = 0;

void onLeftPulse() {
  leftTicks++;
}

void setupEncoder() {
  pinMode(2, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(2), onLeftPulse, RISING);
}
```

- **Na co uważać:** funkcja przerwania (`onLeftPulse`) musi być błyskawiczna (nigdy nie wywołuj `Serial.print()` ani `delay()` wewnątrz przerwania!), a `leftTicks` w `loop()` odczytuj atomowo w bloku `noInterrupts()` / `interrupts()`.

---

## Ulepszenie 4 i 5 — Magistrala I2C: żyroskop MPU6050 + ekran LCD1602

Ponieważ zostawiliśmy piny **`A4` (`SDA`)** i **`A5` (`SCL`)** całkowicie wolne, możesz podpiąć **kilka modułów I2C równolegle** do gniazda **`IIC`** na Sensor Shield V5! Każdy moduł ma własny adres:
- **`gyro-module` (MPU6050, Kit 02):** adres **`0x68`** (lub `0x69`). Całkując prędkość kątową wokół osi Z (`deg/s`), możesz:
  - Utrzymywać idealnie prosty tor jazdy (`błąd = zadanyKąt - aktualnyKąt`, korekta PWM lewej/prawej strony!).
  - Robić **dokładne skręty 90° i 180°** niezależnie od poślizgu podłogi i stanu baterii!
  - *Kontrola napięcia:* większość płytek GY-521 MPU6050 ma wbudowany stabilizator 3,3 V LDO (mały 5-nóżkowy układ przy pinie `VCC`), dzięki czemu akceptują 5 V na `VCC` — upewnij się na swojej płytce zanim podasz 5 V!
- **`lcd1602-i2c` (Kit 01):** adres **`0x27`** (lub `0x3F`). Zamontowany na górnym pokładzie pokazuje na żywo stan robota (`OBS 34cm`, `LINE 010`, `PWM 165`) bez ciągania laptopa po podłodze!

---

## Ulepszenie 6 i 7 — Klakson, światła hamowania, ochrona przed krawędzią i wywrotką

- **Klakson / pikacz cofania (`buzzer-active` na `A3`):** `digitalWrite(A3, HIGH)` daje sygnał przy wykryciu przeszkody lub cofaniu! (Jeśli używasz `buzzer-passive-small`, wywołuj `tone(A3, 1000, 120)` — `tone()` korzysta z Timer2, więc nadal nie gryzie się z `D5`/`D6` ani `D9`!).
- **Światła LED (`led-5mm-red` / `led-5mm-blue` + `resistor-220`):** zawsze dawaj **rezystor 220 Ω szeregowo** z każdą pojedynczą diodą (`D13` lub wolny pin → `220 Ω` → anoda LED → `G`).
- **Czujnik krawędzi stołu (`obstacle-ir` z Kit 02):** skieruj pionowo w dół przed przednimi kołami; gdy podłoga zniknie, natychmiast `stopBrake()` i cofanie!
- **Wyłącznik bezpieczeństwa (`tilt-switch`):** automatycznie odcina silniki, gdy ktoś podniesie lub przewróci auto.

---

## Ulepszenie 8 — Sterowanie Wi-Fi z telefonu na `esp32-devkit` (Kit 04)

Chcesz sterować pojazdem ze strony WWW na telefonie? Masz dwie czyste drogi z posiadanym `esp32-devkit`:

1. **Droga A — Najprostsza i w 100% bezpieczna dla 5 V (koprocesor UART):**
   - Całe Arduino Uno + Sensor Shield V5 + L298N + czujniki zostają dokładnie tak jak w Lekcjach 00–08!
   - Na `esp32-devkit` stawiasz sieć Wi-Fi (Access Point) i prosty panel przycisków WWW, a ESP32 wysyła 1-bajtowe komendy (`'F'`, `'B'`, `'L'`, `'R'`, `'S'`) przez UART do gniazda `COM` na Sensor Shield V5.
   - **KRYTYCZNA ZASADA 3,3 V:** piny GPIO w `esp32-devkit` pracują **wyłącznie na 3,3 V — NIE tolerują 5 V!**
     - `ESP32 TX` (3,3 V) → `Uno RX` (5 V): bezpieczne bezpośrednio (Uno rozpoznaje 3,3 V jako `HIGH`).
     - `Uno TX` (5 V) → `ESP32 RX` (3,3 V): **MUSI przejść przez dzielnik napięcia** (np. `resistor-1k` szeregowo + `2 × resistor-1k` = 2 kΩ do masy → obniża 5 V bezpiecznie do 3,33 V)! Albo w ogóle nie podłączaj linii Uno→ESP32 przy sterowaniu jednokierunkowym.
2. **Droga B — Bezpośrednie zastąpienie Uno przez ESP32:**
   - `esp32-devkit` steruje bezpośrednio `ENA/ENB/IN1–IN4` na L298N (L298N poprawnie odczytuje logikę 3,3 V jako `HIGH`!).
   - **KRYTYCZNA ZASADA 3,3 V:** wyjście `ECHO` czujnika HC-SR04 wystawia **5,0 V**! **KONIECZNIE** daj dzielnik napięcia (`1 kΩ` + `2 kΩ` do masy z Twojego zapasu `resistor-1k`) między `ECHO` a pinem ESP32, a moduły `line-tracker-module` zasil z `3.3V`!

## Schemat ideowy

![Schemat ideowy — Lekcja 09 — Rozbudowa i ulepszenia pojazdu (z części, które już masz!)](../images/schematics/pl/09-esp32-upgrade-schematic.png)

## Co dalej w tym repozytorium?

- Chcesz zgłębić pojedyncze komponenty (przyciski, przerwania, magistrale, wyświetlacze)? Kontynuuj w [lessons/components/pl/](../../components/pl/).
- Gdy wybierzesz swój ulubiony tryb jazdy (Omijanie przeszkód, Śledzenie linii albo Pilot IR) i zechcesz zapisać go jako stały projekt z dokumentacją i schematem w `projects/`, utwórz kolejny numerowany folder zgodnie z [README repozytorium](../../../README.md).
