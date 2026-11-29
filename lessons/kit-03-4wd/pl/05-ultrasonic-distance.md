# Lekcja 05 — Czujnik ultradźwiękowy HC-SR04

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/05-ultrasonic-distance.md)

## Cel

Zrozumieć fizykę i przebiegi czasowe echolokacji w czujniku HC-SR04, czysto podłączyć go do Sensor Shield V5 (`TRIG` = `D10`, `ECHO` = `D11`), zweryfikować dokładność pomiaru w Serial Monitorze oraz dodać prosty filtr medianowy, aby pojedyncze zakłócenia akustyczne nie myliły robota.

## Kryteria sukcesu

- [ ] Potrafisz wyjaśnić cykl `TRIG` (impuls 10 µs) → paczka 40 kHz → `ECHO` (pomiar czasu) oraz wzór `odległość_cm ≈ czas_us / 58,3`.
- [ ] Znasz realne ograniczenia czujnika: martwa strefa <2 cm, stożek ~15°, pochłanianie dźwięku przez miękkie materiały, odbicia ukośne i minimalną przerwę ≥60 ms między pomiarami.
- [ ] Serial Monitor pokazuje stabilną odległość w centymetrach podczas przesuwania płaskiej książki/pudełka od 5 cm do 150 cm przed czujnikiem.

## Części

| Ilość | Część | `parts.yaml` id | Uwagi |
|-------|-------|-----------------|-------|
| 1 | Arduino Uno R3 + Sensor Shield V5 | `arduino-uno-r3`, `sensor-shield-v5` | Zasilanie przez USB |
| 1 | Czujnik ultradźwiękowy HC-SR04 | `ultrasonic-hcsr04` | Wymaga ściśle 5,0 V (~15 mA) |
| 1 | Uchwyt montażowy czujnika | `mounting-bracket-set-4wd` | Skieruj do przodu (na stałe lub na uchwycie serwa pod Lekcję 06) |
| 4 | Przewody żeńsko-żeńskie (F–F) | `jumper-wires` | `VCC`, `GND`, `TRIG`, `ECHO` |

## Wymagania wstępne

- [Lekcja 03 — Nakładka Sensor Shield V5.0](03-sensor-shield-v5.md)

## Jak działa czujnik HC-SR04

Dwa srebrne cylindry to przetworniki piezoelektryczne: **`T`** (Nadajnik) działa jak głośnik ultradźwiękowy o częstotliwości **40 kHz** (niesłyszalnej dla człowieka), a **`R`** (Odbiornik) to mikrofon dostrojony do 40 kHz.

![Przebieg czasowy HC-SR04, stożek 15 stopni i pułapki odbić](../images/pl/05-hcsr04-timing-cone.svg)

### Przebieg jednego pomiaru krok po kroku
1. Arduino wystawia na `TRIG` (`D10`) stan **`HIGH` na 10 µs**, a potem wraca na `LOW`.
2. Moduł HC-SR04 automatycznie wysyła **8 impulsów fali 40 kHz** z nadajnika `T` i podnosi pin `ECHO` (`D11`) w stan **`HIGH`** (+5 V).
3. Fala biegnie do przeszkody, odbija się i wraca do odbiornika `R`.
4. W chwili powrotu echa HC-SR04 opuszcza `ECHO` w stan **`LOW`**.
5. Arduino mierzy czas trwania stanu `HIGH` na `ECHO` funkcją `pulseIn(ECHO, HIGH, 30000UL)`.
6. **Matematyka:** prędkość dźwięku w powietrzu to ~343 m/s = `0,0343 cm/µs`. Ponieważ fala pokonuje drogę **tam i z powrotem** (`2 × odległość`):
   \[
   \text{odległość\_cm} = \frac{t_{\mu s} \times 0,0343}{2} \approx \frac{t_{\mu s}}{58,3}
   \]

### Parametry elektryczne i wejścia/wyjścia

| Pin | Kierunek | Napięcie | Uwagi |
|-----|----------|----------|-------|
| `VCC` | Wejście zasilania | **Ściśle 5,0 V DC** | Nie zasilaj z 3,3 V (czujnik przestaje stabilnie mierzyć). |
| `GND` | Masa | 0 V | Pin `G` na shieldzie. |
| `TRIG` | Wejście cyfrowe (z Uno) | Logika 5 V | Wymaga czystego impulsu `HIGH` 10 µs; przed pomiarem trzymaj `LOW`. |
| `ECHO` | Wyjście cyfrowe (do Uno) | **Logika 5 V** | Bezpieczne na Uno; przy podłączeniu do **3,3 V ESP32** (Lekcja 09) **wymaga dzielnika napięcia**! |

## Przepływ sygnałów

```mermaid
flowchart LR
  UNO["Arduino Uno + Shield V5"] -->|"D10 (S) -> TRIG 10 us"| US["HC-SR04<br/>ultrasonic-hcsr04"]
  US -->|"Fala 40 kHz -> przeszkoda -> echo"| US
  US -->|"Impuls ECHO -> D11 (S)"| UNO
  UNO -->|"Mediana z 3 pomiarów"| SER["Serial Monitor (cm)"]
```

## Okablowanie

W tym teście zostaw koszyk 4×AA **wyłączony** — kabel USB w zupełności wystarczy do zasilenia Uno i HC-SR04 (~60 mA razem).

| Pin HC-SR04 | Pin Sensor Shield V5 | Rząd | Uwagi |
|-------------|----------------------|------|-------|
| `VCC` | **`D10`** (lub `D11`) | **`V`** (5 V) | Stabilizowane 5 V z Uno |
| `GND` | **`D10`** (lub `D11`) | **`G`** | Wspólna masa GND |
| `TRIG` | **`D10`** | **`S`** | Wyjście z Uno |
| `ECHO` | **`D11`** | **`S`** | Wejście do Uno |

## Schemat ideowy

![Schemat ideowy — Lekcja 05 — Czujnik ultradźwiękowy HC-SR04](../images/schematics/pl/05-ultrasonic-schematic.png)

## Szkic testowy z filtrem medianowym (mediana z 3 pomiarów)

Dlaczego warto brać **medianę z 3 pomiarów** zamiast pojedynczego `pulseIn()`? Czujniki ultradźwiękowe od czasu do czasu łapią pojedynczy „strzał” (`0` lub `4 cm`) od drgań podwozia lub odbicia w pokoju. Wybór wartości środkowej z 3 pomiarów natychmiast usuwa takie zakłócenia!

```cpp
// Lesson 05 - HC-SR04 Ultrasonic Distance with Median-of-3 Filtering
// Conflict-free pin map: TRIG = D10, ECHO = D11
const int TRIG_PIN = 10;
const int ECHO_PIN = 11;

// Single raw ping; returns 999 on timeout (no obstacle within ~5 m)
long pingOnceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  // 30,000 us timeout (~515 cm max) prevents pulseIn() from freezing for 1 second!
  unsigned long duration = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (duration == 0) {
    return 999; // Out of range / no echo returned
  }
  return (long)(duration / 58UL);
}

// Take 3 pings spaced by 60 ms (prevents ghost echoes) and return the middle value
long readDistanceMedianCm() {
  long a = pingOnceCm(); delay(60);
  long b = pingOnceCm(); delay(60);
  long c = pingOnceCm();

  // Simple 3-value median
  if ((a <= b && b <= c) || (c <= b && b <= a)) return b;
  if ((b <= a && a <= c) || (c <= a && a <= b)) return a;
  return c;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  digitalWrite(TRIG_PIN, LOW);
  Serial.println("HC-SR04 ready. Move a flat object in front of the sensor...");
}

void loop() {
  long cm = readDistanceMedianCm();
  if (cm >= 999) {
    Serial.println("Clear / out of range (> 400 cm)");
  } else {
    Serial.print("Distance: ");
    Serial.print(cm);
    Serial.println(" cm");
  }
  delay(150);
}
```

## Na co uważać (pułapki akustyczne w praktyce)

1. **Zawsze podawaj timeout w `pulseIn()`:** domyślny timeout Arduino to **1 000 000 µs (cała 1 sekunda!)**. Bez `30000UL` auto na otwartej przestrzeni „zamrażałoby się” na sekundę przy każdym pomiarze!
2. **Odstęp ≥ 60 ms między pomiarami:** wysyłanie impulsów co 5 ms sprawia, że spóźnione echo z *poprzedniego* impulsu wpada w okno *kolejnego* pomiaru — generując fałszywe przeszkody „5 cm” w pustym pokoju.
3. **Martwa strefa (< 2–3 cm):** gdy przeszkoda dotyka samych głośniczków, odbiornik łapie drgania własne obudowy i zwraca bzdurne wyniki.
4. **Ściany pod kątem i miękkie tkaniny:** skieruj czujnik w poduszkę albo w gładką ścianę pod kątem 45° — zobaczysz jak odczyt skacze na `999`! Dźwięk odbija się w bok albo zostaje pochłonięty przez materiał. Pamiętaj o tym, budując tor z przeszkodami w Lekcji 07.
5. **„Zawieszanie się” tanich klonów HC-SR04 po timeoucie:** jeśli Twój egzemplarz po spojrzeniu w pustą przestrzeń na stałe zwraca `0`, chwilowe przełączenie `ECHO_PIN` na `OUTPUT` `LOW` na 10 µs i z powrotem na `INPUT` odblokowuje układ.

## Weryfikacja

- [ ] Przytrzymaj płaską książkę 20 cm przed czujnikiem (zmierz linijką) → Serial pokazuje `19–21 cm`.
- [ ] Odsuń książkę płynnie na 50 cm i 100 cm → odczyty rosną płynnie bez losowych przeskoków.
- [ ] Skieruj w otwarty pokój (>4 m) → wypisuje `Clear / out of range` bez sekundowej zawiechy.
- [ ] Przetestuj czujnik na miękkiej poduszce i skośnej ścianie, żeby na żywo zobaczyć ograniczenia ultradźwięków!

## Dalej

[Lekcja 06 — Serwo SG90 i głowica skanująca (pan)](06-servo-ultrasonic-pan.md)
