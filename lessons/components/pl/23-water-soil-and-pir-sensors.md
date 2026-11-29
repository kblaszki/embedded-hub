# Lekcja 23 — Czujniki poziomu wody, wilgotności gleby i ruchu PIR

| Pole | Wartość |
|------|---------|
| **Stage** | Sensors |
| **Etap (PL)** | Czujniki |
| **Status** | Ready |
| **Parts focus** | `water-sensor`, `soil-moisture`, `pir-motion` |

## Podgląd komponentów

| <img src="../../../inventory/images/water-sensor.jpg" width="110" alt="water-sensor" /> | <img src="../../../inventory/images/soil-moisture.jpg" width="110" alt="soil-moisture" /> | <img src="../../../inventory/images/pir-motion.jpg" width="110" alt="pir-motion" /> |
|:---:|:---:|:---:|
| `water-sensor` | `soil-moisture` | `pir-motion` |

## Cel

Poznać najważniejszą zasadę żywotności sond rezystancyjnych (`water-sensor`, `soil-moisture`) — **kluczowanie zasilania `VCC` z pinu `D7`**, aby elektroliza nie zjadła miedzianych ścieżek w kilka dni — oraz opanować czujnik ruchu **PIR `pir-motion` (HC-SR501)** (czas rozgrzewania, potencjometry czasu i czułości, zworka `H`/`L`) w jednym układzie na Arduino Uno.

## Kryteria sukcesu

- [ ] Rozumiesz, dlaczego stałe zasilanie 5 V niszczy miedziane ścieżki `water-sensor` i `soil-moisture` (elektroliza), a włączanie `D7` tylko na 10 ms podczas pomiaru wydłuża ich życie 100-krotnie.
- [ ] Znasz oba pomarańczowe potencjometry (`Time Delay`, `Sensitivity`), zworkę `H`/`L` oraz obowiązkowe **30–60 s rozgrzewania** czujnika `pir-motion`.
- [ ] Zmoczenie sondy lub machnięcie ręką przed `pir-motion` zapala LED alarmową na `D8` i raportuje stan w Serial Monitorze.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/water-sensor.jpg" width="48" alt="water-sensor" /> <img src="../../../inventory/images/soil-moisture.jpg" width="48" alt="soil-moisture" /> | 1 | Czujnik poziomu wody **lub** wilgotności gleby | `water-sensor` lub `soil-moisture` |
| <img src="../../../inventory/images/pir-motion.jpg" width="48" alt="pir-motion" /> | 1 | Czujnik ruchu PIR (klasa HC-SR501, biała kopułka) | `pir-motion` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Dioda LED 5 mm + rezystor 220 Ω *(alarm)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md)

## Pojęcia

### 1. Sondy rezystancyjne (`water-sensor` i `soil-moisture`) — ochrona przed korozją!
Obie płytki mają odsłonięte miedziane/cynowane ścieżki:
- **`water-sensor` (czerwona płytka z paskami):** woda zwiera ścieżki → wyższy poziom = **wyższe** `analogRead(A0)` (`0` sucho → ~`600` zanurzony). **Górna elektronika SMD musi pozostać całkowicie sucha!**
- **`soil-moisture` (widełki + płytka LM393):** sucha ziemia ma dużą rezystancję (`A0` ok. `900–1023`); mokra przewodzi lepiej (`A0` spada do `300–500`). *(Kierunek odwrotny niż w `water-sensor`!)*
- **PUŁAPKA KOROZJI:** podpięcie `VCC` na stałe do `5V` powoduje ciągły prąd elektrolizy w wodzie/ziemi i **rozpuszcza ścieżki w 2–5 dni**! Zamiast tego podepnij `VCC` sondy do **`D7`**: ustaw `D7 HIGH`, poczekaj `10 ms`, odczytaj `A0` i natychmiast ustaw `D7 LOW`!

### 2. Czujnik ruchu PIR (`pir-motion`, HC-SR501)
Wykrywa ruch ciepłych obiektów (ludzi/zwierząt) poprzez zmianę promieniowania podczerwonego przez białą soczewkę Fresnela:
- **Zasilanie:** `5V` (`4,5–20 V`, wbudowany stabilizator 3,3 V), `GND`, **`OUT`** (`3,3 V HIGH` = ruch, czysto czytane jako `HIGH` przez Uno `D2`!).
- **Rozgrzewanie:** po podaniu zasilania odczekaj **30–60 sekund**, aż ustabilizuje się tło IR pokoju (fałszywe alarmy na starcie są normalne!).
- **Dwa pomarańczowe potencjometry:** **`Tx` (Czas podtrzymania)** — od ~3 s (maksymalnie w lewo!) do ~5 min (w prawo); **`Sx` (Czułość/zasięg)** — ok. 3–7 m.
- **Zworka (`H` vs `L`):** **`H` (Powtarzalny)** trzyma `HIGH` tak długo, jak trwa ruch; **`L` (Pojedynczy)** opada po czasie `Tx` przed kolejnym wyzwoleniem.

## Okablowanie

![Schemat: sonda wody/gleby zasilana z D7 na A0, czujnik ruchu PIR na D2 i LED alarmowa na D8](../images/wiring/23-water-soil-and-pir-sensors.jpg)

| Arduino Uno | Czujnik / Wyjście | Uwagi |
|-------------|-------------------|-------|
| `D7` (`OUTPUT`) | `water-sensor` / `soil-moisture` `VCC` | Włączane tylko na 10 ms podczas pomiaru! |
| `A0` | `water-sensor` `S` / `soil-moisture` `AO` | Odczyt analogowy |
| `5V` | `pir-motion` `VCC` | Stałe 5 V (30–60 s rozgrzewania!) |
| `D2` (`INPUT`) | `pir-motion` `OUT` | `HIGH` (3,3 V) = wykryto ruch |
| `GND` | `GND` wszystkich czujników + katoda LED | Wspólna masa |
| `D8` | `220 Ω` → anoda LED → `GND` | Dioda alarmowa |

## Schemat ideowy

![Schemat ideowy — Lekcja 23 — Czujniki poziomu wody, wilgotności gleby i ruchu PIR](../images/schematics/pl/23-water-soil-and-pir-sensors.png)

## Minimalny szkic (odczyt antykorozyjny sondy + czujnik PIR)

```cpp
// Lesson 23 - Power-gated water/soil probe (D7/A0) + PIR motion (D2) -> Alert LED (D8)
constexpr uint8_t PROBE_PWR_PIN = 7;
constexpr uint8_t PROBE_AO_PIN  = A0;
constexpr uint8_t PIR_PIN       = 2;
constexpr uint8_t LED_PIN       = 8;

int readProbeSafely() {
  digitalWrite(PROBE_PWR_PIN, HIGH);
  delay(10); // Brief settle time
  int val = analogRead(PROBE_AO_PIN);
  digitalWrite(PROBE_PWR_PIN, LOW); // Cut power immediately to stop corrosion!
  return val;
}

void setup() {
  Serial.begin(9600);
  pinMode(PROBE_PWR_PIN, OUTPUT);
  digitalWrite(PROBE_PWR_PIN, LOW);
  pinMode(PIR_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  Serial.println("Wait ~30 s for PIR warm-up. Touch probe with damp paper or wave hand...");
}

void loop() {
  int probeVal = readProbeSafely();
  bool motion  = (digitalRead(PIR_PIN) == HIGH);

  // For water-sensor: wet > 250. (For soil-moisture dry alert, check probeVal > 750)
  bool waterDetected = (probeVal > 250);
  digitalWrite(LED_PIN, (motion || waterDetected) ? HIGH : LOW);

  Serial.print("Probe="); Serial.print(probeVal);
  Serial.print(" | PIR="); Serial.println(motion ? "MOTION" : "idle");
  delay(1000); // Poll probe once per second -> 1% duty cycle!
}
```

## Częste błędy

- **Zanurzanie górnej części `water-sensor` z elementami SMD:** zamaczaj wyłącznie dolne paski!
- **`pir-motion` „wisi” na `HIGH` przez kilka minut:** przekręć pomarańczowy potencjometr czasu `Tx` maksymalnie **w lewo** (~3 s).
- **Pomylenie kolejności pinów `pir-motion`:** delikatnie zdejmij białą plastikową kopułkę — pod spodem na PCB są wyraźne podpisy `VCC`, `OUT`, `GND`!

## Weryfikacja

1. Dotknij pasków `water-sensor` wilgotną chusteczką lub zanurz końcówkę w wodzie → `Probe` skacze z `~0` do `300–600` i zapala się LED `D8`!
2. Po ~30 s rozgrzewania machnij dłonią 1 m przed `pir-motion` → wypisuje `PIR=MOTION` i zapala LED `D8`!

## Dalej

1. [24 — Czujnik ultradźwiękowy HC-SR04 i pulsometr optyczny](24-ultrasonic-hcsr04-and-pulse.md) — pomiar odległości echem i fali tętna PPG.

---

### Zobacz też

Opcjonalnie: [projects/06-proximity-alarms](../../../projects/06-proximity-alarms/) oraz [projects/08-lcd-sensors](../../../projects/08-lcd-sensors/).

---

**Dostępne też:** [English](../en/23-water-soil-and-pir-sensors.md)
