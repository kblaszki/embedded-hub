# Lekcja 06 — Serwo SG90 i głowica skanująca (pan)

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/06-servo-ultrasonic-pan.md)

## Cel

Zrozumieć wewnętrzną budowę mikroserwa (pętla sprzężenia z potencjometrem i sterowanie szerokością impulsu 50 Hz), wycentrować mechanicznie SG90 na 90° **zanim** przykręcisz uchwyt ultradźwiękowy, podłączyć je do pinu `D9` na Sensor Shield V5 oraz obracać głowicą HC-SR04 w lewo, na środek i w prawo z podglądem odległości.

## Kryteria sukcesu

- [ ] Rozumiesz różnicę między sygnałem PWM serwa (50 Hz, szerokość impulsu 1,0–2,0 ms = kąt) a PWM silników (wypełnienie = prędkość).
- [ ] Wiesz, że biblioteka `Servo.h` na Arduino Uno przejmuje **Timer1** (wyłączając `analogWrite()` na `D9`/`D10`) — i dlatego serwo na `D9` nie koliduje z PWM silników na `D5`/`D6`.
- [ ] Wycentrowałeś wał SG90 elektrycznie na `90°` **przed** założeniem uchwytu, dzięki czemu `90°` patrzy prosto, `150°` w lewo, a `30°` w prawo.
- [ ] Głowica obraca się płynnie, bez bzyczenia na skrajnych pozycjach i bez resetowania Arduino.

## Części

| Ilość | Część | `parts.yaml` id | Uwagi |
|-------|-------|-----------------|-------|
| 1 | Uno + Sensor Shield V5 + HC-SR04 | `arduino-uno-r3`, `sensor-shield-v5`, `ultrasonic-hcsr04` | Z Lekcji 05 (`TRIG=D10`, `ECHO=D11`) |
| 1 | Mikroserwo 9 g (SG90) | `servo-sg90` | Wtyczka 3-pin: Brązowy (`G`), Czerwony (`V`), Pomarańczowy (`S`) |
| 1 | Zestaw uchwytów głowicy | `mounting-bracket-set-4wd` | Mocuje SG90 na przodzie + trzyma HC-SR04 na orczyku |

## Wymagania wstępne

- [Lekcja 05 — Czujnik ultradźwiękowy HC-SR04](05-ultrasonic-distance.md)

## Jak działa mikroserwo SG90

W przeciwieństwie do zwykłego silnika DC, który kręci się w kółko, serwo SG90 ma w środku kompletny **układ zamkniętej pętli regulacji położenia**:
1. Malutki silnik DC + plastikową przekładnię o dużym przełożeniu.
2. **Potencjometr** sprzężony z wałem wyjściowym, który na bieżąco mierzy rzeczywisty kąt obrotu.
3. **Układ sterujący**, który porównuje szerokość impulsu z Arduino z pozycją potencjometru i kręci silnikiem dotąd, aż błąd spadnie do zera.

![Sygnał 50 Hz PWM dla serwa SG90 i geometria skanowania głowicy](../images/pl/06-sg90-pan-pwm-geometry.svg)

### PWM dla serwa vs PWM dla silników (nie myl ich!)
- **PWM silników (`analogWrite` na `D5`/`D6`):** ~980 Hz; *procent wypełnienia* (0–100%) decyduje o prędkości.
- **PWM serwa (`Servo.h` na `D9`):** stała częstotliwość **50 Hz** (jeden impuls co **20 ms**); dokładny **czas trwania impulsu w milisekundach** wyznacza docelowy kąt:
  - `~1,0 ms` → `0°` (skrajnie w prawo)
  - `~1,5 ms` → `90°` (środek / na wprost)
  - `~2,0 ms` → `180°` (skrajnie w lewo)

### Parametry elektryczne i pułapki

| Parametr | Typowa wartość SG90 | Dlaczego to ważne |
|----------|---------------------|-------------------|
| Napięcie pracy | `4,8 – 6,0 V` (nominalnie **5,0 V**) | Nigdy nie podłączaj bezpośrednio do >6 V ani baterii 9 V! |
| Prąd w spoczynku | `~10 mA` | Minimalny, gdy nic nie blokuje orczyka. |
| Prąd podczas ruchu | `~100 – 250 mA` | Bezpieczne z USB / 5 V Uno, gdy pracuje samo serwo. |
| **Skok prądu przy starcie / blokadzie** | **`500 – 750 mA`** | **Jeśli orczyk uderzy w blokadę albo naciągnie kable, może zresetować Arduino!** |
| Zębatki | Plastikowe (nylon) | **Nigdy nie przekręcaj orczyka siłą ręką** pod zasilaniem (i unikaj bez zasilania) — łatwo zerwać zęby! |

## Przepływ sygnałów

```mermaid
flowchart LR
  UNO["Arduino Uno + Shield V5"] -->|"D9 (S) -> PWM 50 Hz"| SRV["Serwo SG90<br/>servo-sg90"]
  SRV -->|"Obraca uchwyt 30..150 deg"| US["HC-SR04<br/>ultrasonic-hcsr04"]
  UNO -->|"D10 TRIG / D11 ECHO"| US
```

## Okablowanie

3-pinową wtyczkę SG90 wpinasz bezpośrednio w **kolumnę `D9`** na Sensor Shield V5 — **zawsze sprawdź kolory przewodów z nadrukiem `G`, `V`, `S` przed wpięciem!**

| Kolor przewodu SG90 | Sensor Shield V5 (kolumna `D9`) | Funkcja |
|---------------------|---------------------------------|---------|
| **Brązowy** (lub czarny) | **`G`** | Masa (`GND`) |
| **Czerwony** | **`V`** | Zasilanie +5 V |
| **Pomarańczowy** (lub żółty) | **`S`** | Sygnał sterujący (`D9`, Timer1 przez `Servo.h`) |

Czujnik HC-SR04 zostaje podłączony tak jak w Lekcji 05 (`TRIG` = `D10`, `ECHO` = `D11`, `VCC` = `V`, `GND` = `G`). Zostaw lekki luz na jego 4 przewodach, żeby głowica mogła obracać się o ±60° bez ciągnięcia za wtyczki!

## Schemat ideowy

![Schemat ideowy — Lekcja 06 — Serwo SG90 i głowica skanująca (pan)](../images/schematics/pl/06-servo-pan-schematic.png)

## Krok 1 (KRYTYCZNY): Wycentruj serwo na 90° ZANIM przykręcisz orczyk!

Jeśli przykręcisz uchwyt HC-SR04 na losowej pozycji wału, a program wyśle `90°`, serwo szarpnie w obudowę i może zerwać zębatki albo zablokować się! Zawsze rób to w tej kolejności:

1. **Zostaw biały orczyk i uchwyt HC-SR04 ZDJĘTE z wieloklinu serwa.**
2. Wepnij SG90 do `D9` (`G–V–S`), wgraj szkic poniżej (albo na chwilę zakomentuj zawartość `loop()`) i pozwól `pan.write(90)` ustawić goły wał idealnie na środek.
3. Odłącz USB, nasuń orczyk z uchwytem HC-SR04 skierowany **idealnie na wprost** i dokręć małą środkową śrubkę!

## Szkic skanowania głowicą

W tym teście koszyk 4×AA zostaw **wyłączony**. Otwórz **Serial Monitor (9600 baud)**.

```cpp
// Lesson 06 - SG90 Ultrasonic Pan Scan
// Conflict-free pin map: Servo = D9 (Timer1), HC-SR04 TRIG = D10, ECHO = D11
#include <Servo.h>

const int SERVO_PIN = 9;
const int TRIG_PIN  = 10;
const int ECHO_PIN  = 11;

// Stay well inside mechanical end-stops (30..150 instead of 0..180)
const int ANGLE_RIGHT  = 30;
const int ANGLE_CENTER = 90;
const int ANGLE_LEFT   = 150;

Servo pan;

long pingOnceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  return us ? (long)(us / 58UL) : 999;
}

long readDistanceMedianCm() {
  long a = pingOnceCm(); delay(60);
  long b = pingOnceCm(); delay(60);
  long c = pingOnceCm();
  if ((a <= b && b <= c) || (c <= b && b <= a)) return b;
  if ((b <= a && a <= c) || (c <= a && a <= b)) return a;
  return c;
}

long lookAndMeasure(int angle) {
  pan.write(angle);
  delay(400); // Wait for SG90 to finish moving & settle mechanically
  return readDistanceMedianCm();
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);

  pan.attach(SERVO_PIN);
  pan.write(ANGLE_CENTER);
  delay(600);
  Serial.println("SG90 + HC-SR04 pan scan ready.");
}

void loop() {
  long dLeft   = lookAndMeasure(ANGLE_LEFT);
  long dCenter = lookAndMeasure(ANGLE_CENTER);
  long dRight  = lookAndMeasure(ANGLE_RIGHT);

  Serial.print("LEFT (150): ");   Serial.print(dLeft);   Serial.print(" cm  |  ");
  Serial.print("CENTER (90): ");  Serial.print(dCenter); Serial.print(" cm  |  ");
  Serial.print("RIGHT (30): ");   Serial.print(dRight);  Serial.println(" cm");

  delay(800);
}
```

## Częste błędy

- **Odwrotnie wpięta wtyczka SG90** (Brązowy na `S`, Pomarańczowy na `G`): serwo nie działa i może się grzać — zawsze sprawdzaj **Brązowy = `G`**, **Czerwony = `V`**, **Pomarańczowy = `S`**.
- **Serwo ciągle bzyczy na `0°` lub `180°`:** tanie klony SG90 mają realny zakres ok. 15°–165°! Zakres `30°–150°` omija mechaniczne blokady i chroni zasilanie.
- **Arduino resetuje się przy szybkim obrocie serwa:** słaby hub USB albo wyczerpana bateria 9 V! Na biurku wpinaj USB prosto w port płyty głównej, a w Lekcji 09 dodaj dedykowaną przetwornicę 5 V (`buck-mp1584`) na niebieski terminal (`SEL` zdjęta).
- **Zamienione Lewo/Prawo w Serial Monitorze:** zależnie od tego, jak przykręciłeś serwo, `150°` może patrzeć w prawo zamiast w lewo. Po prostu zamień wartości stałych `ANGLE_LEFT` i `ANGLE_RIGHT`!

## Weryfikacja

- [ ] Dla `90°` „oczy” HC-SR04 patrzą prosto przed siebie.
- [ ] Dla `150°` głowica patrzy w lewo, a dla `30°` w prawo bez napinania przewodów.
- [ ] Przysłonięcie ręką z lewej strony zmienia WYŁĄCZNIE odczyt `LEFT (150)`.
- [ ] Serwo jest ciche (nie drga i nie bzyczy) podczas pauzy 800 ms.

## Dalej

[Lekcja 07 — Autonomiczne omijanie przeszkód](07-obstacle-avoidance.md)
