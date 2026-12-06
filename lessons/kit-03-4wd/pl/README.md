# Kit 03 — Kurs budowy pojazdu 4WD (Polski)

**Produkt:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) — wariant **4WD Kit**  
**Spis części:** [inventory/kits/kit-03-4wd.md](../../../inventory/kits/kit-03-4wd.md) · **Dostępne też:** [English](../en/README.md)

![Złożony czterokołowy robot 4WD](../images/kit-03-4wd-assembled.jpg)

Ten kurs składa jednego robota. Każda lekcja dokłada jeden element i zostawia poprzednie przewody na miejscu. Na końcu są dwa szkice: omijanie kartonu i jazda po taśmie. Logika jedzie z USB, koła z czterech AA, a pin `+5V` mostka i niebieski zacisk nakładki zostają puste.

## Spis lekcji (zalecana kolejność)

| # | Lekcja | Co dokładujesz do robota |
|---|--------|----------------------------|
| 00 | [Zasilanie, zanim cokolwiek podłączysz](00-kit-overview-and-power.md) | Jedyna dozwolona sieć: 4×AA na `+12V`, USB na Uno, wspólna masa. Pin `+5V` mostka i niebieski zacisk zostają puste |
| 01 | [Podwozie](01-chassis-assembly.md) | Dolny pokład, cztery silniki, mostek, koszyk bez ogniw. Góra jeszcze nie skręcona |
| 02 | [Pierwszy prąd](02-l298n-motor-driver.md) | Koła w powietrzu. Zworki `ENA`/`ENB` założone. Kierunek poprawiasz na zaciskach |
| 03 | [Nakładka](03-sensor-shield-v5.md) | Te same cztery sygnały na `S`. `V` puste. Ten sam szkic |
| 04 | [Pierwsza jazda](04-4wd-drive-and-pwm.md) | Zworki `ENA`/`ENB` schodzą. `D5` i `D6`. Metr po podłodze |
| 05 | [Odległość](05-ultrasonic-distance.md) | HC-SR04 na sztywno. Szkic nie rusza kół. `cm = us / 58.2` |
| 06 | [Głowica](06-servo-ultrasonic-pan.md) | SG90 na `D9`. Orczyk dopiero po 90°. Zakres 60°–120° |
| 07 | [Omijanie](07-obstacle-avoidance.md) | Ten sam kabel. Próg 25 cm, skan, skręt. Pierwszy samodzielny przejazd |
| 08 | [Linia](08-line-following.md) | Trzy czujniki na `A0`–`A2`. To jest pełne okablowanie zestawu |
| 09 | [Kompletny robot](09-upgrades-and-expansions.md) | Lista przed każdym włączeniem. Dwa szkice, zero nowych przewodów |

## Bezkonfliktowa mapa pinów całego kursu

Zaprojektowana tak, aby biblioteka **`Servo.h` (Timer1)** nigdy nie wyłączała sprzętowego **PWM silników (`D5`/`D6` na Timer0)**, a najcenniejsze piny pod rozbudowę zostały wolne:

| Funkcja | Pin | Rząd na shieldzie | Uwagi |
|---------|-----|-------------------|-------|
| Prędkość lewej strony `ENA` | **`D5`** | `S` (PWM) | Timer0 — działa równolegle z `Servo.h` |
| Kierunek lewej strony `IN1` / `IN2` | **`D4`** / **`D7`** | `S` | Zamień `OUT1`/`OUT2`, jeśli lewa strona kręci w tył |
| Prędkość prawej strony `ENB` | **`D6`** | `S` (PWM) | Timer0 — działa równolegle z `Servo.h` |
| Kierunek prawej strony `IN3` / `IN4` | **`D8`** / **`D12`** | `S` | Zamień `OUT3`/`OUT4`, jeśli prawa strona kręci w tył |
| Serwo głowicy (`servo-sg90`) | **`D9`** | `G–V–S` | Timer1 (`Servo.h`) |
| HC-SR04 `TRIG` / `ECHO` | **`D10`** / **`D11`** | `G–V–S` | Tylko 5 V |
| Czujniki linii IR L / C / R | **`A0`** / **`A1`** / **`A2`** | `G–V–S` | Cyfrowe `DO` (lub analogowe `AO`) |
| Wolne piny pod ulepszenia | `D2`/`D3`, `A3`, `A4`/`A5`, `D13`, `D0`/`D1` | — | Przerwania, buzzer, I2C, dioda statusu, UART |

## 4 złote zasady bezpieczeństwa zanim włączysz zasilanie

1. **Zawsze stawiaj podwozie na podstawce (koła w powietrzu)** przy pierwszym teście każdego nowego szkicu z silnikami.
2. **Nigdy nie zasilaj silników z pinu `5V` Arduino ani z samego USB** — prąd silników płynie bezpośrednio z baterii na zaciski `VMS`/`GND` modułu L298N.
3. **Nigdy nie podawaj napięcia >5,0 V na niebieskie złącze śrubowe Sensor Shield V5 przy założonej zworce `SEL`.**
4. **Zawsze łącz masy (`GND`)** między koszykiem baterii, L298N i Arduino Uno / Sensor Shield V5.

Zacznij tutaj → [Lekcja 00 — Przegląd zestawu i architektura zasilania](00-kit-overview-and-power.md)
