# Kit 03 — Kurs budowy pojazdu 4WD (Polski)

**Produkt:** [Smart robot car chassis kit 2WD/4WD for Arduino](https://pl.aliexpress.com/item/1005006682320516.html) — wariant **4WD Kit**  
**Spis części:** [inventory/kits/kit-03-4wd.md](../../../inventory/kits/kit-03-4wd.md) · **Dostępne też:** [English](../en/README.md)

![Złożony czterokołowy robot 4WD](../images/kit-03-4wd-assembled.jpg)

Ten kurs przeprowadzi Cię krok po kroku od rozpakowania zestawu aż po w pełni działającego, autonomicznego robota 4WD i jego rozbudowę. W każdej lekcji nie tylko podłączysz przewody i wgrasz kod, ale dokładnie zrozumiesz **jak działają poszczególne podzespoły**, jakie mają wejścia i wyjścia, jakiego zasilania potrzebują oraz na jakie pułapki elektryczne musisz uważać, żeby nic nie uszkodzić.

## Spis lekcji (zalecana kolejność)

| # | Lekcja | Czego się nauczysz i co zbudujesz |
|---|--------|-----------------------------------|
| 00 | [Przegląd zestawu i architektura zasilania](00-kit-overview-and-power.md) | I/O i parametry każdej części, limity Uno, 4×AA vs USB vs jazda bez kabla, wspólna masa |
| 01 | [Montaż mechaniczny podwozia 4WD](01-chassis-assembly.md) | Dolny i górny pokład z akrylu, montaż 4× silników TT, kół, dystansów i prowadzenie przewodów |
| 02 | [Silniki TT i sterownik L298N (mostek H)](02-l298n-motor-driver.md) | Silniki szczotkowe DC, tabela prawdy mostka H, spadek ~2 V, zworka `5V_EN`, test na podstawce |
| 03 | [Nakładka Sensor Shield V5.0](03-sensor-shield-v5.md) | Rzędy `G–V–S`, pułapka niebieskiego terminala i zworki `SEL`, czyste przepięcie L298N |
| 04 | [Jazda 4WD i sterowanie prędkością PWM](04-4wd-drive-and-pwm.md) | Sterowanie różnicowe, PWM na `ENA`/`ENB` (`D5`/`D6`), martwa strefa i korekta jazdy na wprost |
| 05 | [Czujnik ultradźwiękowy HC-SR04](05-ultrasonic-distance.md) | Fizyka fali 40 kHz, przebieg `TRIG`/`ECHO`, stożek 15°, odbicia ukośne, filtr medianowy |
| 06 | [Serwo SG90 i głowica skanująca (pan)](06-servo-ultrasonic-pan.md) | Sygnał 50 Hz (1–2 ms), centrowanie 90° przed skręceniem, konflikt Timer1, skoki prądu |
| 07 | [Autonomiczne omijanie przeszkód](07-obstacle-avoidance.md) | Maszyna stanów Sense–Decide–Act, zatrzymanie + skan lewo/prawo, wyjazd ze ślepego zaułka |
| 08 | [Śledzenie linii (3× czujnik IR)](08-line-following.md) | TCRT5000 + komparator LM393, strojenie potencjometrów, płynne skręty PWM i odzyskiwanie linii |
| 09 | [Rozbudowa i ulepszenia pojazdu](09-upgrades-and-expansions.md) | Konkretne modyfikacje z Twojego `parts.yaml`: `buck-mp1584`, pilot IR, enkodery, MPU6050, LCD, ESP32 |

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
