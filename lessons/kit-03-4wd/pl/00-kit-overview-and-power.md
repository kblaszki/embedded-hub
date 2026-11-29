# Lekcja 00 — Przegląd zestawu, anatomia części i architektura zasilania

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/00-kit-overview-and-power.md)

## Cel

Poznać każdy element elektroniczny i mechaniczny z zestawu Kit 03, zrozumieć jego wejścia, wyjścia, wymagane napięcie i pobór prądu oraz opanować architekturę zasilania **zanim** podłączysz pierwszy przewód — dzięki temu niczego nie spalisz i unikniesz tajemniczych resetów Arduino.

## Kryteria sukcesu

- [ ] Potrafisz przypisać każdy element z pudełka do grupy: **Sterownik**, **Zasilanie**, **Aktuatory (wyjścia)**, **Czujniki (wejścia)** i **Mechanika**.
- [ ] Rozumiesz, dlaczego pin GPIO Arduino Uno nie może zasilać silnika bezpośrednio (bezpieczny limit 20 mA vs prąd rozruchowy silników 1–6 A).
- [ ] Wyjaśnisz spadek napięcia ~2 V na L298N, dlaczego 4×AA (~6 V) nie wystarcza stabilizatorowi 5 V na L298N oraz jak bezpiecznie zasilać pojazd na biurku (USB) i na podłodze.
- [ ] Znasz pułapkę zworki `SEL` na Sensor Shield V5 oraz zasadę **wspólnej masy (`GND`)**.

## Spis części zestawu Kit 03

| Ilość | Część | `parts.yaml` id | Kategoria | Napięcie pracy | Typowy prąd |
|-------|-------|-----------------|-----------|----------------|-------------|
| 1 | Arduino Uno R3 | `arduino-uno-r3` | Sterownik | Logika 5 V (`7–12 V` na `VIN`/gniazdo DC) | ~45 mA w spoczynku |
| 1 | Arduino Sensor Shield V5.0 | `sensor-shield-v5` | Nakładka | Szyna 5 V (piny `G–V–S`) | Pasywna (<5 mA LED) |
| 1 | Podwójny mostek H L298N | `l298n-motor-driver` | Sterownik mocy | `VMS` 5–35 V (najlepiej 7–12 V), logika 5 V | Do 2 A/kanał (szczytowo) |
| 4 | Silnik z przekładnią TT (3–6 V) | `gear-motor-tt` | Aktuator | 3–6 V DC | ~180 mA luzem / **1,0–1,5 A przy zablokowaniu (każdy!)** |
| 1 | Mikroserwo 9 g (SG90) | `servo-sg90` | Aktuator | 4,8–6,0 V DC (nominalnie 5 V) | ~100 mA ruch / **500–750 mA skok** |
| 1 | Czujnik ultradźwiękowy HC-SR04 | `ultrasonic-hcsr04` | Czujnik | Ściśle 5,0 V DC | ~15 mA |
| 3 | Czujnik śledzenia linii IR | `line-tracker-module` | Czujnik | 3,3–5,0 V DC (na Uno 5 V) | ~20 mA szt. (~60 mA razem) |
| 1 | Koszyk na baterie 4×AA | `battery-holder-4aa` | Zasilanie | ~6,0 V (alkaliczne) / ~4,8 V (NiMH) | Zależy od ogniw (1–3 A) |
| 1 | Kabel USB | `usb-cable-uno` | Zasilanie / Dane | 5,0 V USB | Limit portu PC 500 mA |
| 4 | Koła plastikowe z oponą (~65 mm) | `tire-tt` | Mechanika | — | — |
| 4 | Tarcze szczelinowe enkodera | `encoder-disc-tt` | Mechanika | Pasywne (wymagają transoptora później) | — |
| 4 | Uchwyty montażowe silników TT | `motor-mount-tt` | Mechanika | — | — |
| 2 | Płyty podwozia z akrylu | `chassis-acrylic-4wd` | Mechanika | — | — |
| 1 | Płytki i uchwyty montażowe | `uno-mount-plate`, `sensor-board-mount-4wd`, `mounting-bracket-set-4wd` | Mechanika | — | — |
| 1 | Dystanse, śrubki, przewody, instrukcja | `standoff-screw-kit`, `jumper-wires`, `assembly-drawings-4wd` | Osprzęt | — | — |

## Wymagania wstępne

Brak — zacznij od tej lekcji, zanim weźmiesz do ręki śrubokręt lub przewód.

## Jak wszystkie elementy współpracują w jednym układzie

![Złożony czterokołowy robot 4WD](../images/kit-03-4wd-assembled.jpg)

Robot jeżdżący działa w pętli **Zbieraj dane (Sense) → Decyduj (Think) → Wykonuj ruch (Act)** i zawsze ma dwie rozdzielone domeny zasilania: nisko-prądową **logikę 5 V** oraz wysoko-prądowe **zasilanie silników**:

```mermaid
flowchart LR
  subgraph Power["Domeny zasilania (wspólne GND!)"]
    BAT["Koszyk 4xAA (~6 V)<br/>battery-holder-4aa"]
    USB["USB 5 V lub 9 V VIN<br/>Zasilanie logiki"]
  end

  subgraph Sense["Wejścia (Czujniki)"]
    US["HC-SR04<br/>ECHO (D11)"]
    IR["3x IR Line<br/>DO (A0, A1, A2)"]
  end

  subgraph Think["Sterownik"]
    UNO["Arduino Uno R3 +<br/>Sensor Shield V5"]
  end

  subgraph Act["Wyjścia (Aktuatory)"]
    L298["Mostek H L298N<br/>ENA/ENB + IN1..IN4"]
    MOT["4x Silniki TT<br/>Lewa // Prawa"]
    SRV["Serwo SG90<br/>Głowica Pan (D9)"]
  end

  US --> UNO
  IR --> UNO
  UNO -->|"TRIG (D10)"| US
  UNO -->|"D4,D5,D6,D7,D8,D12"| L298
  UNO -->|"PWM 50 Hz (D9)"| SRV
  BAT -->|"VMS / GND"| L298
  L298 -->|"OUT1-4"| MOT
  USB -->|"Logika 5 V"| UNO
```

## Ściągawka: wejścia, wyjścia i limity elektryczne

### 1. Arduino Uno R3 (`arduino-uno-r3`) — Mózg robota
- **Mikrokontroler:** ATmega328P (16 MHz), **logika 5 V** (`LOW` ≈ 0 V, `HIGH` ≈ 5 V).
- **Piny cyfrowe (`D0`–`D13`):** mogą pracować jako `INPUT`, `INPUT_PULLUP` lub `OUTPUT`.
  - **Bezpieczny limit prądu:** **20 mA na jeden pin** (40 mA to granica trwałego uszkodzenia układu!), **200 mA łącznie** dla całego mikrokontrolera.
  - **Sprzętowy PWM (`analogWrite`):** piny `D3, D5, D6, D9, D10, D11`. Uwaga: biblioteka `Servo.h` przejmuje Timer1, co **wyłącza PWM na `D9` i `D10`**.
  - **Przerwania sprzętowe:** `D2` (`INT0`) i `D3` (`INT1`) — w tym kursie zostawiamy je wolne pod enkodery lub odbiornik pilota IR!
- **Piny analogowe (`A0`–`A5`):** 10-bitowy przetwornik ADC (`0`–`1023` dla zakresu `0`–`5 V`). Mogą działać też jako zwykłe piny cyfrowe! `A4` (`SDA`) i `A5` (`SCL`) to **magistrala I2C** — zostawiamy je wolne pod LCD i żyroskop MPU6050.
- **Piny zasilania:**
  - **Port USB:** stabilizowane 5 V (limit ok. 500 mA z bezpiecznikiem polimerowym).
  - **Gniazdo DC / pin `VIN`:** wejście na wbudowany stabilizator liniowy 5 V (AMS1117). Wymaga **7–12 V** (poniżej 7 V napięcie 5 V zaczyna spadać!).
  - **Pin `5V`:** wyjście 5 V (podawanie tam zasilania z zewnątrz omija zabezpieczenia — podanie >5,5 V natychmiast uszkodzi płytkę!).

### 2. Dlaczego NIGDY nie podłączamy silników prosto do pinów Arduino
Pojedynczy silnik `gear-motor-tt` pobiera ~180 mA na biegu jałowym i **800–1500 mA przy zablokowaniu wału** (np. przy starcie albo gdy auto oprze się o ścianę). Cztery silniki ruszające naraz potrafią chwilowo pociągnąć **3–5 A** — ponad **100×** więcej niż wytrzyma pin Arduino! Dodatkowo cewki silnika przy wyłączaniu generują wysokonapięciowe **przepięcia indukcyjne**. Moduł **L298N** działa jak wzmacniacz mocy i ma wbudowane diody zabezpieczające przed przepięciami.

### 3. Zestawienie wejść i wyjść wszystkich modułów

| Moduł | Wejścia do modułu | Wyjścia z modułu | Kierunek względem Uno |
|-------|-------------------|------------------|-----------------------|
| `l298n-motor-driver` | Zasilanie (`VMS`, `GND`), sygnały (`ENA`, `ENB`, `IN1–IN4`) | Przełączane wyjścia mocy DC (`OUT1–OUT4`), opcjonalne `+5V` | **Uno → L298N** (Wyjście) |
| `gear-motor-tt` | 2 przewody zasilania DC (polaryzacja = kierunek obrotu) | Moment obrotowy na dwustronnym wale | **L298N → Silnik** |
| `servo-sg90` | Zasilanie 5 V + sygnał PWM 50 Hz (impuls 1,0–2,0 ms) | Ustawienie kąta orczyka (~0°–180°) | **Uno → Serwo** (Wyjście) |
| `ultrasonic-hcsr04` | Zasilanie 5 V + impuls `TRIG` 10 µs | Impuls `ECHO` (czas stanu HIGH ∝ odległość) | **Dwukierunkowy** (Wyj. + Wej.) |
| `line-tracker-module` | Zasilanie 5 V + odbite światło IR od podłoża | Wyjście cyfrowe `DO` (HIGH/LOW względem progu potencjometru) | **Czujnik → Uno** (Wejście) |
| `sensor-shield-v5` | Piny z Uno + opcjonalne złącze śrubowe 5 V | Uporządkowane kolumny `G–V–S` + złącza magistral | **Pasywny rozdzielacz** |

## Architektura zasilania — najczęstsze źródło problemów

Przeanalizuj uważnie poniższy schemat — zrozumienie go rozwiązuje 90% problemów z jeżdżącymi robotami:

![Architektura zasilania i spadki napięcia w zestawie Kit 03](../images/pl/00-power-architecture.svg)

### Pułapka #1: Spadek ~2 V na L298N a koszyk 4×AA
- Układ L298N jest zbudowany na starszych tranzystorach bipolarnych Darlingtona, które „zjadają” **~1,8–2,5 V** (zamieniając różnicę w ciepło na radiatorze).
- Przy **4× świeżych bateriach alkalicznych AA (~6,0 V)** na wejściu `VMS`, na same silniki trafia `6,0 V − 2,0 V ≈ 4,0 V`. Na gładkiej podłodze ze świeżymi bateriami auto pojedzie bez problemu, **ale**:
  - **4× akumulatorki NiMH AA** mają tylko `4 × 1,2 V = 4,8 V` → silniki dostają `~2,8 V` i mogą mieć problem z ruszeniem na dywanie!
  - Gdy baterie alkaliczne lekko się rozładują (do ~5,0 V), pojazd wyraźnie słabnie.

### Pułapka #2: Dlaczego wyjście `+5V` z L298N jest zawodne przy 4×AA
- Na płytce L298N znajduje się liniowy stabilizator 5 V (78M05), aktywny gdy założona jest zworka `5V_EN`.
- Stabilizator 78M05 wymaga **co najmniej 7,0 V na wejściu `VMS`**, aby utrzymać stabilne 5,0 V (jego spadek własny to ~2 V).
- Gdy na `VMS` podasz tylko 6,0 V z 4×AA, na wyjściu `+5V` pojawia się zaledwie **~4,2–4,6 V**, a w momencie startu 4 silników napięcie spada jeszcze bardziej → **Arduino Uno resetuje się w trakcie jazdy (brown-out)!**

### Pułapka #3: Jak bezpiecznie zasilać Arduino (biurko vs podłoga)

| Scenariusz | Zasilanie silników (`L298N VMS`) | Zasilanie Arduino Uno + czujników | Ocena bezpieczeństwa |
|------------|----------------------------------|-----------------------------------|----------------------|
| **Testy na biurku (Lekcje 02–06)** | `battery-holder-4aa` (~6 V świeże alkaliczne) | **Kabel USB** (`usb-cable-uno`) z komputera | **Najlepsze do nauki!** Działa Serial Monitor, a Uno nigdy nie resetuje się od silników. |
| **Jazda po podłodze (części z Kit-01 + Kit-03)** | `battery-holder-4aa` (~6 V) | **Bateria 9 V** przez `battery-snap-9v` do gniazda DC / `VIN` Uno | **Czyste i bezpieczne!** Logika Uno jest całkowicie odizolowana od przysiadania baterii silników. |
| **Docelowy upgrade (Lekcja 09)** | **Pakiet 2S Li-ion (7,4–8,4 V)** lub **6×AA (9 V)** | Przetwornica `buck-mp1584` (z Kit 02) ustawiona na **5,00 V** → niebieski terminal shielda (`SEL` zdjęta pod serwo lub Uno `5V`) | **Wersja PRO!** Większy moment silników, stabilne 5,0 V, zero resetów. |
| **Zasilanie Uno z wyjścia `+5V` L298N przy 4×AA** | `battery-holder-4aa` (~6 V) | L298N `+5V` → Uno `5V` | **Niestabilne** — spodziewaj się losowych resetów przy starcie silników lub ruchu serwa SG90. |

> **NIGDY nie podłączaj napięcia >5,5 V do niebieskiego złącza śrubowego na Sensor Shield V5 przy założonej zworce `SEL`!** Gdy zworka `SEL` jest założona, niebieski terminal jest połączony wprost z szyną `5V` Arduino (omija stabilizator Uno), co grozi natychmiastowym spaleniem ATmega328P i HC-SR04.

### Pułapka #4: Obowiązkowa wspólna masa (`GND`)
Prąd płynie wyłącznie w zamkniętym obwodzie. Stan `HIGH` na pinie `D4` oznacza „+5 V **względem masy GND Arduino**”. Jeśli zacisk `GND` na L298N nie ma bezpośredniego połączenia przewodem z `GND` Arduino / pinem `G` na shieldzie, L298N nie rozpozna stanów `HIGH`/`LOW` i silniki będą stać lub chaotycznie drgać. Zawsze łącz: **Bateria `−` ↔ L298N `GND` ↔ Uno/Shield `GND`**.

## Schemat ideowy

![Schemat ideowy — Lekcja 00 — Przegląd zestawu, anatomia części i architektura zasilania](../images/schematics/pl/00-power-schematic.png)

## Checklista bezpieczeństwa przed budową

- [ ] **Sprawdź zworki przed włączeniem zasilania:** na L298N `5V_EN` założona (tylko dopóki `VMS ≤ 12 V`), na Sensor Shield `SEL` założona (a niebieskie złącze śrubowe puste!).
- [ ] **Nie przepinaj przewodów pod napięciem:** odłącz USB i wyłącz koszyk baterii (lub wyjmij jedno ogniwo) przed każdą zmianą połączeń.
- [ ] **Uważaj na zwarcia na biurku:** akryl jest izolatorem, ale luźna śrubka M3 albo metalowy blat pod płytką Uno lub L298N potrafi zrobić natychmiastowe zwarcie.
- [ ] **Jeśli masz multimetr:** zmierz napięcie koszyka baterii (~6,0 V świeże alkaliczne) i sprawdź polaryzację czerwony (`+`) / czarny (`−`) przed dokręceniem śrubek terminala.

## Dalej

[Lekcja 01 — Montaż mechaniczny podwozia 4WD](01-chassis-assembly.md)
