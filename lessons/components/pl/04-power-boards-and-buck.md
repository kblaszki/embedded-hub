# Lekcja 04 — Moduły zasilania, koszyki baterii i przetwornica MP1584

| Pole | Wartość |
|------|---------|
| **Stage** | Fundamentals |
| **Etap (PL)** | Podstawy |
| **Status** | Ready |
| **Parts focus** | `arduino-uno-r3`, `breadboard-power`, `buck-mp1584`, `battery-holder`, `battery-holder-4aa`, `battery-snap-9v` |

## Podgląd komponentów

| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="110" alt="arduino-uno-r3" /> | <img src="../../../inventory/images/breadboard-power.jpg" width="110" alt="breadboard-power" /> | <img src="../../../inventory/images/buck-mp1584.jpg" width="110" alt="buck-mp1584" /> | <img src="../../../inventory/images/battery-holder.jpg" width="110" alt="battery-holder" /> | <img src="../../../inventory/images/battery-holder-4aa.jpg" width="110" alt="battery-holder-4aa" /> | <img src="../../../inventory/images/battery-snap-9v.jpg" width="110" alt="battery-snap-9v" /> |
|:---:|:---:|:---:|:---:|:---:|:---:|
| `arduino-uno-r3` | `breadboard-power` | `buck-mp1584` | `battery-holder` | `battery-holder-4aa` | `battery-snap-9v` |

## Cel

Poznać wszystkie źródła zasilania i stabilizatory z Twojego inwentarza — piny zasilania Arduino Uno (`USB`, `VIN`, `5V`, `3.3V`), zasilacz płytki stykowej oraz regulowaną przetwornicę impulsową MP1584EN — aby bezpiecznie zasilać każdy układ bez ryzyka spalenia elektroniki.

## Kryteria sukcesu

- [ ] Potrafisz porównać `USB` (5 V / 500 mA), `VIN`/gniazdo DC (7–12 V), pin `5V` i pin `3.3V` (~50 mA maks.) na `arduino-uno-r3`.
- [ ] Wiesz, jak ustawić zworki 3,3 V / OFF / 5 V na `breadboard-power` i sprawdzić polaryzację szyn przed wpięciem elementów.
- [ ] Potrafisz ustawić `buck-mp1584` na dokładnie **5,00 V** multimetrem **zanim** podłączysz jakiekolwiek obciążenie.
- [ ] Rozumiesz, dlaczego wszystkie domeny zasilania w jednym układzie muszą mieć wspólną masę `GND`.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/breadboard-power.jpg" width="48" alt="breadboard-power" /> | 1 | Zasilacz płytki stykowej | `breadboard-power` |
| <img src="../../../inventory/images/buck-mp1584.jpg" width="48" alt="buck-mp1584" /> | 1 | Przetwornica step-down MP1584EN | `buck-mp1584` |
| <img src="../../../inventory/images/battery-holder-4aa.jpg" width="48" alt="battery-holder-4aa" /> <img src="../../../inventory/images/battery-snap-9v.jpg" width="48" alt="battery-snap-9v" /> | 1 | Koszyk 4×AA lub klips baterii 9 V | `battery-holder-4aa`, `battery-snap-9v`, `battery-holder` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Płytka stykowa | `breadboard` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | LED 5 mm + rezystor 220 Ω | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | kilka | Przewody | `jumper-wires` |

## Wymagania wstępne

- [01 — Płytka stykowa, LED, rezystor](01-breadboard-led-resistor.md)

## Pojęcia

### 1. Piny zasilania Arduino Uno R3 (`arduino-uno-r3`)
- **Port USB:** stabilizowane **5,0 V** (do ~500 mA z bezpiecznikiem polimerowym). Najlepszy do testów na biurku.
- **Gniazdo DC / `VIN`:** zasila wbudowany stabilizator liniowy 5 V (AMS1117). Wymaga **7–12 V** (`battery-snap-9v` pasuje idealnie; koszyk 4×AA ~6 V to za mało!).
- **Pin `5V`:** stabilizowane wyjście 5,0 V (maks. ~400 mA z USB). Nigdy nie podawaj tu >5,5 V.
- **Pin `3.3V`:** wyjście małego prądu **3,3 V** (~50–150 mA maks.). Wystarczy dla drobnych czujników (`rfid-rc522`, `gyro-module`), nigdy dla silników ani Wi-Fi.

### 2. Zasilacz płytki stykowej (`breadboard-power`, klasa MB102)
- Wpina się bezpośrednio w krawędź płytki `breadboard` i zasila niezależnie obie długie szyny zasilania.
- **Wejście:** 6,5–12 V przez gniazdo DC (lub USB).
- **Wyjścia:** każda szyna ma żółtą zworkę wybierającą **`5V`**, **`OFF`** lub **`3.3V`** (łącznie maks. ~500–700 mA).
- **Uwaga:** dopasuj znak `+` na module do czerwonej linii `+` na płytce stykowej!

### 3. Przetwornica buck MP1584EN (`buck-mp1584`)
- **Impulsowy stabilizator obniżający (step-down):** zamienia wyższe napięcie DC (`4,5–28 V`) ze sprawnością ~85–92% na niższe regulowane (`0,8–20 V`) przy prądzie do ~1,5–2 A ciągłym (znacznie chłodniejsza niż stabilizatory liniowe!).
- **Wejścia:** `IN+`, `IN−`. **Wyjścia:** `OUT+`, `OUT−`.
- **Złota zasada:** `buck-mp1584` przychodzi z fabryki z przypadkowym napięciem! **Zawsze zasil najpierw samo `IN+`/`IN−`, zmierz `OUT+`/`OUT−` multimetrem i przekręć mały potencjometr na `5,00 V` (lub `3,30 V`) przed podłączeniem reszty układu.**

### 4. Koszyki baterii (`battery-snap-9v`, `battery-holder-4aa`, `battery-holder`)
- **Bateria 9 V (`battery-snap-9v`):** duża rezystancja wewnętrzna (dobra dla Uno `VIN` + czujników, słaba do silników!).
- **Koszyk 4×AA (`battery-holder-4aa`):** ~6,0 V ze świeżych alkalicznych (~4,8 V NiMH), większy prąd — dobry do L298N, za niski do Uno `VIN`.

## Okablowanie

![Schemat: szyny zasilania, breadboard-power i przetwornica MP1584](../images/wiring/04-power-boards-and-buck.svg)

Przykładowy bezpieczny układ z Arduino Uno: zasil LED na breadboardzie z `breadboard-power` (lub wyregulowanej `buck-mp1584`), a Uno mierzy napięcie szyny przez dzielnik `10 kΩ + 10 kΩ` na `A0` (ze wspólną masą `GND`!).

| Źródło / MCU | Połączenie | Uwagi |
|--------------|------------|-------|
| Bateria 9 V (`battery-snap-9v`) | `buck-mp1584` `IN+` / `IN−` (lub gniazdo DC `breadboard-power`) | Pilnuj czerwony `+` / czarny `−` |
| `buck-mp1584` `OUT+` (**ustawione 5,00 V!**) | Szyna `+` breadboardu → `220 Ω` → anoda LED | Potwierdź 5,00 V miernikiem najpierw |
| `buck-mp1584` `OUT−` | Szyna `−` breadboardu **oraz** Uno `GND` | Obowiązkowe wspólne GND |
| Szyna `+` breadboardu | `10 kΩ` → Uno `A0` → `10 kΩ` → `GND` | Bezpieczny dzielnik 2:1 (mierzy do 10 V!) |

## Schemat ideowy

![Schemat ideowy — Lekcja 04 — Moduły zasilania, koszyki baterii i przetwornica MP1584](../images/schematics/pl/04-power-boards-and-buck.png)

## Minimalny szkic (monitor napięcia zewnętrznej szyny na Uno)

```cpp
// Lesson 04 - Monitor an external power rail safely using a 10k/10k 2:1 divider on A0
constexpr uint8_t SENSE_PIN = A0;

void setup() {
  Serial.begin(9600);
  Serial.println("External rail voltage monitor (2:1 divider on A0)...");
}

void loop() {
  int raw = analogRead(SENSE_PIN);
  // Divider halves the rail voltage, so multiply measured pin voltage by 2.0
  float railVolts = (raw * (5.0f / 1023.0f)) * 2.0f;

  Serial.print("Measured rail: ");
  Serial.print(railVolts, 2);
  Serial.println(" V");
  delay(500);
}
```

## Częste błędy

- Podpięcie `buck-mp1584` do Arduino lub czujników bez wcześniejszego wyregulowania potencjometru → natychmiastowe przepięcie.
- Zwarcie szyny `+5V` z `breadboard-power` z pinem `5V` Uno, gdy podłączony jest też kabel USB → dwa stabilizatory 5 V walczą ze sobą (łącz **`GND`**, nie dwie szyny `5V`!).
- Zostawienie zworki `breadboard-power` na `5V` przy układach 3,3 V (`rfid-rc522`, `esp32-devkit`).

## Weryfikacja

1. Multimetrem (albo szkicem z dzielnikiem 2:1 na `A0`) potwierdź napięcie szyny **`4,9–5,1 V`**.
2. Dioda LED świeci stabilnie z zewnętrznego zasilania, a Serial Monitor wypisuje ok. `5.00 V`.
3. Stabilizator/przetwornica jest chłodna pod obciążeniem samej LED.

## Dalej

1. [05 — Potencjometr jako wejście analogowe](05-potentiometer-analog-input.md) — odczyt płynnych napięć przez `analogRead()`.
2. [06 — Tranzystory i silniki DC](06-transistors-and-dc-motors.md) — bezpieczne sterowanie silnikiem z zewnętrznego 5 V.

---

### Bezpieczeństwo

Nigdy nie odwracaj polaryzacji baterii (`+` ↔ `−`) na `buck-mp1584` ani na pinie `5V` Uno. Zawsze odłączaj zasilanie przed zmianą zworek.

---

**Dostępne też:** [English](../en/04-power-boards-and-buck.md)
