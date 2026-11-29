# Lekcja 03 — Nakładka Arduino Sensor Shield V5.0

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/03-sensor-shield-v5.md)

## Cel

Poznać wszystkie bloki złączy i zworki na nakładce Arduino Sensor Shield V5.0, bezpiecznie nałożyć ją na Arduino Uno R3 oraz przenieść przewody sterujące L298N na kolumny `G–V–S` bez zmieniania ani jednej linijki kodu z Lekcji 02.

## Kryteria sukcesu

- [ ] Potrafisz wskazać piny **`G`** (GND), **`V`** (5 V) i **`S`** (Sygnał) w dowolnej kolumnie cyfrowej (`D0`–`D13`) i analogowej (`A0`–`A5`).
- [ ] Rozumiesz działanie **zworki `SEL`** oraz **niebieskiego złącza śrubowego** — i wiesz, dlaczego podanie tam 4×AA (~6 V) lub 9 V przy założonej zworce `SEL` może uszkodzić Uno!
- [ ] Nakładka leży równo na Uno bez pogiętych pinów, a test silników z Lekcji 02 przechodzi bezbłędnie przez shielda.

## Części

| Ilość | Część | `parts.yaml` id | Rola w tej lekcji |
|-------|-------|-----------------|-------------------|
| 1 | Arduino Uno R3 | `arduino-uno-r3` | Płytka bazowa z Lekcji 02 |
| 1 | Arduino Sensor Shield V5.0 | `sensor-shield-v5` | Rozbija każdy pin Uno na 3-pinową kolumnę `G–V–S` |
| 1 | Podwozie + L298N + koszyk 4×AA | `l298n-motor-driver`, `battery-holder-4aa` | Przetestowane w Lekcji 02 |
| 5+ | Przewody żeńsko-żeńskie (F–F) | `jumper-wires` | Łączą męskie piny L298N z męskimi pinami `S`/`G` shielda |

## Wymagania wstępne

- [Lekcja 02 — Silniki TT i sterownik L298N (mostek H)](02-l298n-motor-driver.md)

## Jak działa Sensor Shield V5.0

Samo Arduino Uno R3 ma tylko **jeden** pin `5V` i **trzy** piny `GND` — bardzo niewygodne, gdy musisz podłączyć naraz serwo, czujnik ultradźwiękowy i trzy czujniki linii IR (to aż 5 modułów wymagających 5 V i GND!).

**Sensor Shield V5.0** rozwiązuje to całkowicie **pasywnie** (nie ma na nim żadnego procesora ani konwertera — to czysta płytka rozdzielcza): każdy pin Uno (`D0`–`D13` i `A0`–`A5`) dostaje własną 3-pinową kolumnę:
- **`S` (Signal — zwykle żółty lub górny rząd):** połączony 1:1 dokładnie z tym samym numerem pinu na Uno.
- **`V` (VCC / +5 V — zwykle czerwony lub środkowy rząd):** wspólna szyna zasilania czujników i serw.
- **`G` (Ground — zwykle czarny lub dolny rząd):** wspólna masa połączona z `GND` Uno.

![Mapa złączy Arduino Sensor Shield V5.0 i przydział pinów kursu](../images/pl/03-sensor-shield-v5-map.svg)

### Przewodnik po wszystkich blokach na płytce

| Nazwa bloku | Piny Uno | Przeznaczenie | Czy używamy w kursie? |
|-------------|----------|---------------|-----------------------|
| **`0`–`13` (`G–V–S`)** | `D0`–`D13` | Główne I/O cyfrowe, PWM, Serwo, Ultradźwięki | **Tak** (`D4–D12` w Lekcjach 03–08; `D2/D3` wolne na ulepszenia!) |
| **`A0`–`A5` (`G–V–S`)** | `A0`–`A5` | Kolumny analogowe lub cyfrowe | **Tak** (`A0–A2` dla 3× czujników linii IR; `A3` wolny) |
| **`IIC`** | `A4` (`SDA`), `A5` (`SCL`), `5V`, `GND` | Gniazdo magistrali I2C | **Upgrade** (Lekcja 09: `lcd1602-i2c`, `gyro-module` MPU6050) |
| **`COM` / `Bluetooth`** | `D0` (`RX`), `D1` (`TX`), `5V`, `GND` | Sprzętowy UART (Serial) | **Upgrade** (Lekcja 09: Bluetooth lub mostek `esp32-devkit`) |
| **`Niebieski terminal` (`VCC`/`GND`)** | Szyna **`V`** shielda + `GND` | Zewnętrzne **stabilizowane 5,0 V** dla prądożernych serw | **Opcjonalnie** (Lekcja 09 z `buck-mp1584` ustawionym na 5,00 V!) |
| **Zworka `SEL`** | Łączy `VCC` terminala ↔ `5V` Uno | Wybiera źródło zasilania pinów `V` | **Krytyczne — przeczytaj ostrzeżenie niżej!** |
| **`URF01` / `APC220` / `SD` / `LCD`** | Współdzielone z pinami cyfrowymi/SPI | Dodatkowe gniazda pod stare moduły | Nieużywane (zostaw puste, by uniknąć konfliktów) |
| **Przycisk `RESET`** | `RESET` Uno | Restartuje program bez odłączania zasilania | Wygodny, bo nakładka zasłania oryginalny przycisk na Uno |

### KRYTYCZNA PUŁAPKA — Niebieskie złącze śrubowe i zworka `SEL`

Zanim kiedykolwiek wkręcisz przewód w niebieski terminal, zobacz jak działa zworka `SEL` wewnątrz płytki:

```mermaid
flowchart LR
  UNO5["Szyna 5V Uno<br/>(z USB lub stabilizatora Uno)"] --- SEL{"Zworka SEL"}
  BLUE["Niebieski terminal<br/>Wejście VCC"] --- VBUS["Wszystkie piny 'V' shielda<br/>(D0..D13, A0..A5)"]
  SEL --- VBUS
```

1. **Tryb domyślny i bezpieczny (Lekcje 03–08): zworka `SEL` ZAŁOŻONA, niebieski terminal PUSTY.**
   - Wszystkie piny `V` biorą stabilizowane 5 V bezpośrednio z Arduino Uno.
   - Całkowicie bezpieczne przy zasilaniu z USB albo z baterii 9 V w gnieździe DC Uno.
2. **Tryb zewnętrznego 5 V pod serwa (upgrade w Lekcji 09): zworka `SEL` ZDJĘTA, stabilizowane 5,00 V w niebieskim terminalu.**
   - Zasila wszystkie piny `V` (w tym prądożerne `servo-sg90`) z przetwornicy `buck-mp1584` ustawionej multimetrem na **5,00 V** — **bez** cofania napięcia na szynę `5V` Uno i bez konfliktu z USB!
   - Masa `GND` nadal jest wspólna przez płytkę.
3. **TRYB NIEBEZPIECZNY (NIGDY TEGO NIE RÓB!):**
   - Podłączenie koszyka 4×AA (~6,0 V ze świeżych ogniw) lub baterii 9 V do niebieskiego terminala **przy założonej zworce `SEL`** podaje >5,5 V wprost na mikrokontroler ATmega328P, układ USB i HC-SR04 → **ryzyko natychmiastowego spalenia elektroniki!**
   - Nigdy też nie puszczaj prądu silników przez Sensor Shield — silniki ZAWSZE biorą prąd bezpośrednio z baterii na zaciski `VMS` L298N.

## Montaż i przepięcie krok po kroku

1. **Odłącz całe zasilanie:** wyciągnij kabel USB i wyłącz koszyk 4×AA.
2. **Obejrzyj piny od spodu shielda:** sprawdź, czy żadna nóżka nie jest wygięta na bok.
3. **Wyrównaj i dociśnij równo:** dopasuj męskie goldpiny `sensor-shield-v5` do gniazd `arduino-uno-r3` (uwaga: nowsze Uno R3 ma po 2 dodatkowe otwory koło `AREF`/`IOREF` — wyrównuj od strony **`A5` i `D0`**, sprawdzając aby numer `D0` pokrywał się z `D0`, a `A5` z `A5`!). Dociśnij delikatnie pionowo w dół.
4. **Przepnij przewody sterujące L298N na shielda:**
   - Pamiętaj: wejścia logiczne L298N potrzebują wyłącznie **Sygnału (`S`)** i **wspólnej masy (`G`)** — **nigdy** nie wpinaj `IN1–IN4` w rząd `V`!

| Pin L298N | Pin Sensor Shield V5 | Rząd | Uwagi |
|-----------|----------------------|------|-------|
| `IN1` | **`D4`** | **`S`** (żółty) | Kierunek lewej strony A |
| `IN2` | **`D7`** | **`S`** (żółty) | Kierunek lewej strony B |
| `IN3` | **`D8`** | **`S`** (żółty) | Kierunek prawej strony A |
| `IN4` | **`D12`** | **`S`** (żółty) | Kierunek prawej strony B |
| `GND` | Dowolny pin **`G`** (np. przy `D4`) | **`G`** (czarny) | Obowiązkowa wspólna masa z `−` 4×AA |
| `ENA` / `ENB` | Zostaw zworki założone | — | Przepniemy je na `D5`/`D6` w Lekcji 04! |

5. **Zamknięcie górnego pokładu (teraz jest dobry moment!):** skoro w Lekcji 02 potwierdziłeś już kierunki obrotów wszystkich 4 silników, możesz przełożyć wiązkę przewodów przez środkowy otwór i przykręcić górną płytę akrylową do mosiężnych dystansów!

## Schemat ideowy

![Schemat ideowy — Lekcja 03 — Nakładka Arduino Sensor Shield V5.0](../images/schematics/pl/03-sensor-shield-schematic.png)

## Szkic testowy

**Kod pozostaje bez zmian!** Nakładka przekazuje numery pinów 1:1. Postaw auto na podstawce (koła w powietrzu), podłącz USB, włącz koszyk 4×AA i potwierdź, że szkic z Lekcji 02 nadal poprawnie kręci: Lewa Przód → Lewa Tył → Prawa Przód → Prawa Tył.

## Częste błędy

- **Przesunięcie nakładki o 1 pin podczas wkładania w Uno R3:** przed włączeniem zasilania zawsze porównaj nadruki z boku obu płytek (`D0` nad `D0`, `A0` nad `A0`, `GND` nad `GND`)!
- **Wpięcie `IN1–IN4` w rząd `V` (5 V) zamiast `S` (Sygnał):** silniki są ciągle zablokowane na stałym stanie i ignorują program! Zawsze czytaj literki `S / V / G` na swojej płytce (niektóre klony mają odwróconą kolejność rzędów!).
- **Metalowa obudowa gniazda USB na Uno dotykająca lutów pod Sensor Shieldem:** naklej pasek taśmy izolacyjnej na górę metalowego gniazda USB Uno — tania i pewna ochrona przed zwarciem!

## Weryfikacja

- [ ] `sensor-shield-v5` siedzi równo na `arduino-uno-r3`, żaden pin nie wystaje na bok.
- [ ] Zworka `SEL` jest założona, a niebieskie złącze śrubowe jest **puste**.
- [ ] `IN1–IN4` są w rzędzie **`S`** kolumn `D4, D7, D8, D12`, a `GND` z L298N trafia na pin **`G`**.
- [ ] Test silników z Lekcji 02 przechodzi bez zmian; czerwony przycisk `RESET` na nakładce restartuje sekwencję.

## Dalej

[Lekcja 04 — Jazda 4WD i sterowanie prędkością PWM](04-4wd-drive-and-pwm.md)
