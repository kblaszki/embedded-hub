# Lekcja 04 — Jazda 4WD i sterowanie prędkością PWM

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/04-4wd-drive-and-pwm.md)

## Cel

Odblokować płynną regulację prędkości silników poprzez podłączenie wejść `ENA` i `ENB` modułu L298N do pinów PWM Arduino Uno (`D5` i `D6`), opanować sterowanie różnicowe (jazda prosto, cofanie, obrót w miejscu, łagodne łuki), skorygować znoszenie na boki i odbyć **pierwszą prawdziwą jazdę po podłodze**.

## Kryteria sukcesu

- [ ] Rozumiesz, jak sterowanie różnicowe skręca pojazdem 4WD bez mechanizmu skrętnych kół.
- [ ] Zdjąłeś zworki `ENA` i `ENB` z L298N i podłączyłeś je do `D5` i `D6` (PWM na Timer0 — zero konfliktu z `Servo.h`!).
- [ ] Znalazłeś minimalną wartość PWM, przy której auto rusza na podłodze (martwa strefa) i dostroiłeś `LEFT_TRIM` / `RIGHT_TRIM` do jazdy na wprost.
- [ ] Pojazd wykonuje kontrolowane manewry (przód, łuk, obrót w miejscu, cofanie) bezpiecznie na podłodze.

## Części

| Ilość | Część | `parts.yaml` id | Uwagi |
|-------|-------|-----------------|-------|
| 1 | Złożone auto z Lekcji 03 | `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, `gear-motor-tt`, `battery-holder-4aa` | `IN1–IN4` już podłączone |
| 2 | Dodatkowe przewody F–F | `jumper-wires` | Do `ENA → D5` i `ENB → D6` |
| 1 | (Zalecane na podłogę) Bateria 9 V + klips | `battery-snap-9v` | Z Kit 01 — zasila gniazdo DC / `VIN` Uno bez kabla USB! |

## Wymagania wstępne

- [Lekcja 03 — Nakładka Sensor Shield V5.0](03-sensor-shield-v5.md)

## Jak działa sterowanie różnicowe i regulacja prędkości PWM

### 1. Sterowanie różnicowe (napęd czołgowy / skid-steer 4WD)
Twój robot ma cztery sztywno zamocowane koła, bez drążków kierowniczych. Skręca tak jak czołg:
- **Przód / Tył:** obie strony kręcą się z tą samą prędkością w tym samym kierunku.
- **Obrót w miejscu (Pivot):** lewa strona kręci do tyłu, a prawa do przodu (obrót w lewo) — lub odwrotnie. Ponieważ opony 4WD lekko ślizgają się bokiem po podłodze, obrót w miejscu wymaga **większego momentu** (wyższego PWM) niż jazda prosto!
- **Płynny łuk (wymaga PWM!):** obie strony jadą do przodu, ale jedna wolniej od drugiej (np. Lewa = 200, Prawa = 110 → łagodny zakręt w prawo). To absolutna podstawa płynnego śledzenia linii w Lekcji 08!

![Sterowanie różnicowe oraz przebiegi PWM na ENA/ENB](../images/pl/04-differential-steering-pwm.svg)

### 2. Jak PWM (`analogWrite`) zmienia prędkość silnika
Piny Arduino są cyfrowe — potrafią wystawić tylko **0 V (`LOW`)** lub **5 V (`HIGH`)**, nigdy „2,5 V”. Aby zwolnić silnik DC, funkcja `analogWrite(pin, wartość)` (`0`–`255`) bardzo szybko przełącza `ENA`/`ENB` z częstotliwością **~980 Hz** (na pinach Timer0 `D5` i `D6`):
- `0` = wypełnienie 0% → silnik wyłączony (wybieg).
- `128` ≈ wypełnienie 50% → silnik „widzi” średnio ~50% napięcia.
- `255` = wypełnienie 100% → dokładnie tak samo, jak z założoną zworką `ENA`/`ENB`.

### 3. Dlaczego dokładnie `D5` i `D6` (Timer0)?
Arduino Uno ma 6 pinów PWM rozdzielonych na 3 timery sprzętowe:
- **Timer0 (`D5`, `D6`):** ~980 Hz PWM — **działa bez zakłóceń**, nawet gdy w Lekcji 06 dodamy bibliotekę `Servo.h`!
- **Timer1 (`D9`, `D10`):** zostaje przejęty przez `Servo.h`! Podpięcie tutaj `ENA`/`ENB` po cichu zepsułoby regulację prędkości silników w momencie podłączenia serwa.
- **Timer2 (`D3`, `D11`):** ~490 Hz PWM — pin `D3` zostawiamy wolny jako przerwanie sprzętowe `INT1` pod ulepszenia!

### 4. Martwa strefa silników i korekta jazdy na wprost
- **Martwa strefa (deadzone):** poniżej `analogWrite(~90–120)` na koszyku 4×AA (~4 V po spadku na L298N) silniki TT będą tylko piszczeć bez siły do przełamania tarcia przekładni i opon! **Nie zostawiaj silników piszczących w miejscu** — grzeją się i marnują baterie. Sprawdź swój realny próg ruszania na podłodze (zwykle `130–160`).
- **Znoszenie na bok:** tanie przekładnie TT różnią się prędkością nawet o ±10%. Proste mnożniki w kodzie (`LEFT_TRIM` i `RIGHT_TRIM`, np. `1.00` i `0.92`) natychmiast prostują tor jazdy!

## Zmiana okablowania (odblokowanie PWM)

1. Odłącz zasilanie (wyjmij USB, wyłącz koszyk baterii).
2. **Zdejmij dwie małe czarne zworki** z pinów `ENA` i `ENB` na L298N (schowaj je do pudełka!).
3. Podłącz oba odsłonięte **piny sygnałowe** (zewnętrzny rząd w jednej linii z `IN1–IN4` — sprawdź opis `ENA`/`ENB`; wewnętrzny pin z tyłu to szyna `+5V`!) do Sensor Shielda:

| Pin L298N | Pin Sensor Shield V5 | Rząd | Funkcja |
|-----------|----------------------|------|---------|
| `ENA` | **`D5`** (PWM) | **`S`** | Prędkość lewej strony (`0–255`) |
| `ENB` | **`D6`** (PWM) | **`S`** | Prędkość prawej strony (`0–255`) |
| `IN1` / `IN2` | `D4` / `D7` | `S` | Bez zmian z Lekcji 03 |
| `IN3` / `IN4` | `D8` / `D12` | `S` | Bez zmian z Lekcji 03 |
| `GND` | Dowolny pin `G` | `G` | Bez zmian (wspólna masa) |

> **Uwaga na dwupinowe złącze `ENA`/`ENB`:** tylko JEDEN z dwóch pinów pod zworką to wejście `ENA`/`ENB` — drugi pin z tyłu jest połączony wprost z `+5V`! Omyłkowe wpięcie pinu Arduino `D5` w ten pin `+5V` zrobi zwarcie, gdy `D5` wystawi stan `LOW`! Na standardowych czerwonych płytkach L298N **rząd bliżej krawędzi (w jednej linii z `IN1–IN4`)** to właściwe piny `ENA` i `ENB`.

## Schemat ideowy

![Schemat ideowy — Lekcja 04 — Jazda 4WD i sterowanie prędkością PWM](../images/schematics/pl/04-drive-pwm-schematic.png)

## Kompletny szkic jazdy 4WD z PWM

Przetestuj **najpierw na podstawce (koła w powietrzu)** z USB, a potem postaw pojazd na wolnej podłodze z niezależnym zasilaniem logiki Uno (np. bateria 9 V przez `battery-snap-9v` do gniazda DC Uno + koszyk 4×AA na `VMS` L298N).

```cpp
// Lesson 04 - 4WD Differential Drive & PWM Speed Control
// Conflict-free pin map (ENA/ENB jumpers REMOVED -> D5 / D6)
const int ENA = 5;   // Left PWM  (Timer0)
const int IN1 = 4;
const int IN2 = 7;

const int ENB = 6;   // Right PWM (Timer0)
const int IN3 = 8;
const int IN4 = 12;

// Tune these (0.70 .. 1.00) if your car drifts left or right when driving straight
const float LEFT_TRIM  = 1.00;
const float RIGHT_TRIM = 1.00;

// Signed speed per side: -255 (full reverse) .. 0 (brake) .. +255 (full forward)
void setMotors(int leftSpeed, int rightSpeed) {
  leftSpeed  = constrain((int)(leftSpeed  * LEFT_TRIM),  -255, 255);
  rightSpeed = constrain((int)(rightSpeed * RIGHT_TRIM), -255, 255);

  // Left channel A
  if (leftSpeed > 0) {
    digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);
    analogWrite(ENA, leftSpeed);
  } else if (leftSpeed < 0) {
    digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH);
    analogWrite(ENA, -leftSpeed);
  } else {
    digitalWrite(IN1, LOW);  digitalWrite(IN2, LOW);
    analogWrite(ENA, 255); // Fast active brake
  }

  // Right channel B
  if (rightSpeed > 0) {
    digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);
    analogWrite(ENB, rightSpeed);
  } else if (rightSpeed < 0) {
    digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH);
    analogWrite(ENB, -rightSpeed);
  } else {
    digitalWrite(IN3, LOW);  digitalWrite(IN4, LOW);
    analogWrite(ENB, 255); // Fast active brake
  }
}

void stopBrake() { setMotors(0, 0); }

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  stopBrake();
  Serial.println("4WD PWM demo starting in 3 s...");
  delay(3000); // Gives you 3 seconds to place the car on the floor!
}

void loop() {
  // 1. Controlled cruise forward (~70% PWM)
  Serial.println("Forward (180)");
  setMotors(180, 180);
  delay(1200);
  stopBrake(); delay(500);

  // 2. Smooth arc turn right (left faster than right)
  Serial.println("Arc Right (210 / 120)");
  setMotors(210, 120);
  delay(1000);
  stopBrake(); delay(500);

  // 3. Pivot left in place (needs slightly higher PWM for 4WD tire scrub)
  Serial.println("Pivot Left (-210 / +210)");
  setMotors(-210, 210);
  delay(600);
  stopBrake(); delay(500);

  // 4. Reverse gently
  Serial.println("Reverse (-170)");
  setMotors(-170, -170);
  delay(1000);
  stopBrake(); delay(3000);
}
```

## Wskazówki do jazdy po podłodze i kalibracji

1. **Opóźnienie startowe (`delay(3000)`):** daje Ci 3 sekundy po włączeniu zasilania, żeby spokojnie postawić auto na podłodze.
2. **Gładka podłoga vs dywan:** na dywanie 4WD ma znacznie większy opór przy skręcaniu. Na koszyku 4×AA zacznij od paneli lub płytek.
3. **Korekta prostego toru:** jeśli auto znosi w **prawo**, to lewa strona jest szybsza — zmniejsz `LEFT_TRIM` (np. na `0.90`) i sprawdź ponownie!
4. **Awaryjne zatrzymanie:** chwyć auto za górny pokład i przełącz wyłącznik baterii na OFF.

## Częste błędy

- **Uno się resetuje lub USB rozłącza w chwili podpięcia `ENA`/`ENB`:** wpiąłeś `D5` lub `D6` w tylny pin `+5V` zamiast w przedni pin `ENA`/`ENB`! Odłącz natychmiast i przesuń wtyczkę na pin w linii z `IN1–IN4`.
- **Silniki piszczą przy `140` i auto nie rusza na podłodze:** słabe baterie lub za duży opór podłoża — podnieś wartość do `180–210` albo wymień baterie na świeże alkaliczne (docelowo 2S Li-ion w Lekcji 09).
- **Brak zasilania Uno po odłączeniu USB:** do jazdy bez kabla podłącz osobną baterię 9 V (`battery-snap-9v` z Kit 01) do gniazda DC Arduino Uno!

## Weryfikacja

- [ ] Na podstawce koła wyraźnie wolniej kręcą się przy `150` niż przy `255`.
- [ ] Na wolnej podłodze pojazd jedzie prosto, robi łagodny łuk, obraca się w miejscu i cofa.
- [ ] Wartości `LEFT_TRIM` / `RIGHT_TRIM` są dobrane tak, że odcinek ~1 metra przejeżdża niemal prosto.

## Dalej

[Lekcja 05 — Czujnik ultradźwiękowy HC-SR04](05-ultrasonic-distance.md)
