# Lekcja 02 — Silniki TT i sterownik L298N (podwójny mostek H)

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/02-l298n-motor-driver.md)

## Cel

Zrozumieć od środka zasadę działania silników szczotkowych TT z przekładnią oraz mostka H, podłączyć obie pary silników i koszyk 4×AA do modułu L298N, a następnie przetestować niezależne obroty lewej i prawej strony z Arduino Uno — **z wszystkimi czterema kołami w powietrzu**.

## Kryteria sukcesu

- [ ] Potrafisz wyjaśnić, jak mostek H zmienia kierunek obrotów silnika przez przełączanie czterech tranzystorów.
- [ ] Znasz pełną tabelę prawdy L298N (`ENA/ENB`, `IN1–IN4`: przód, tył, luz/wybieg, aktywne hamowanie).
- [ ] Rozumiesz rolę zworki `5V_EN`, spadek napięcia ~2 V na tranzystorach Darlingtona oraz konieczność wspólnej masy `GND`.
- [ ] Oba lewe koła kręcą się zgodnie do przodu i do tyłu, a potem oba prawe koła — sterowane czysto przez Arduino Uno.

## Części

| Ilość | Część | `parts.yaml` id | Uwagi |
|-------|-------|-----------------|-------|
| 1 | Złożony dolny pokład (4× silniki TT + koła) | `chassis-acrylic-4wd`, `gear-motor-tt`, `tire-tt` | Z Lekcji 01 |
| 1 | Podwójny mostek H L298N | `l298n-motor-driver` | 2 kanały (A = Lewa strona, B = Prawa strona) |
| 1 | Koszyk 4×AA + 4× świeże baterie alkaliczne AA | `battery-holder-4aa` | Zasilanie silników ~6,0 V |
| 1 | Arduino Uno R3 | `arduino-uno-r3` | W tym teście zasilane z USB |
| 1 | Kabel USB | `usb-cable-uno` | Zasilanie logiki + Serial Monitor |
| 5+ | Przewody żeńsko-męskie | `jumper-wires` | `IN1–IN4` + wspólna masa `GND` |

## Wymagania wstępne

- [Lekcja 00 — Przegląd zestawu i architektura zasilania](00-kit-overview-and-power.md)
- [Lekcja 01 — Montaż mechaniczny podwozia 4WD](01-chassis-assembly.md)

## Jak działają te podzespoły

### 1. Żółty silnik z przekładnią TT (`gear-motor-tt`)
Wewnątrz żółtej obudowy siedzi mały **silnik szczotkowy DC klasy 130** (ok. 9 000–12 000 obr./min) połączony z **plastikową przekładnią redukcyjną ~1:48**, która zamienia wysokie obroty na większy moment obrotowy (~150–200 obr./min na kole).
- **Wejścia:** 2 przewody zasilania DC (3–6 V). **Brak elektroniki w środku!** Zamiana `+` z `−` odwraca kierunek obrotów.
- **Pobór prądu:**
  - Luzem w powietrzu: ~150–250 mA na silnik.
  - Jazda po podłodze: ~300–500 mA na silnik.
  - **Zablokowanie wału (stall / start z miejsca):** ~0,8–1,5 A **na jeden silnik!**
- **Łączenie równoległe:** podpięcie Przód-Lewy + Tył-Lewy równolegle do `OUT1`/`OUT2` daje obu silnikom to samo napięcie, a ich prądy się **sumują** (`I_całk = I_przód + I_tył`). Nie przytrzymuj długo zablokowanych kół, by nie przekraczać limitu ~2 A na kanał L298N.

### 2. Podwójny mostek H L298N (`l298n-motor-driver`)
Układ L298N zawiera **dwa niezależne mostki H** (Kanał A = `OUT1/OUT2`, Kanał B = `OUT3/OUT4`), osiem diod zabezpieczających przed przepięciami z cewek silnika oraz wbudowany stabilizator 5 V (78M05).

![Pinout L298N, schemat połączeń, budowa mostka H i tabela prawdy](../images/pl/02-l298n-hbridge-wiring.svg)

#### Dlaczego nazywa się „mostkiem H”?
Cztery klucze tranzystorowe (`S1–S4`) tworzą kształt litery **H**, a silnik jest włączony w poprzeczce:
- Zamknięcie **`S1 + S4`** → prąd płynie z lewej na prawą → silnik kręci **do przodu**.
- Zamknięcie **`S3 + S2`** → prąd płynie z prawej na lewą → silnik kręci **do tyłu**.
- Otwarcie wszystkich kluczy (`ENA = LOW`) → silnik kręci się **luzem (wybieg)**.
- Zamknięcie obu dolnych (`S2 + S4`) lub obu górnych (`S1 + S3`) kluczy (`IN1 == IN2` przy `ENA = HIGH`) → zwiera wyprowadzenia silnika → **szybkie hamowanie elektromagnetyczne**!
- Wewnętrzna logika układu pilnuje, by `S1` i `S2` (po tej samej stronie) nigdy nie zamknęły się naraz (co zrobiłoby zwarcie baterii).

#### Pełna tabela prawdy kanału (identycznie dla kanału B: `ENB`, `IN3`, `IN4`)

| `ENA` | `IN1` | `IN2` | Zachowanie silnika | Zastosowanie |
|-------|-------|-------|--------------------|--------------|
| `LOW` (0) | `X` | `X` | **Wybieg (luz)** | Łagodne zatrzymanie, zerowy prąd hamowania |
| `HIGH` (1) | `HIGH` | `LOW` | **Przód (100% mocy)** | Pełna prędkość do przodu (Lekcje 02–03) |
| `PWM` (0–255) | `HIGH` | `LOW` | **Przód (regulowana prędkość)** | Płynna jazda i łuki (Lekcja 04+) |
| `HIGH` (1) | `LOW` | `HIGH` | **Tył (100% mocy)** | Pełna prędkość wstecz |
| `PWM` (0–255) | `LOW` | `HIGH` | **Tył (regulowana prędkość)** | Kontrolowane cofanie |
| `HIGH` (1) | `LOW` | `LOW` | **Szybkie hamowanie (Brake)** | Ostre zatrzymanie przed przeszkodą / zakrętem |
| `HIGH` (1) | `HIGH` | `HIGH` | **Szybkie hamowanie (Brake)** | Tak samo jak `LOW`/`LOW` |

#### Wejścia, wyjścia i zworki na płytce L298N

| Pin / Zworka | Typ | Parametry i zasady bezpieczeństwa |
|--------------|-----|-----------------------------------|
| `VMS` (często opisany `+12V`) | Wejście zasilania | Plus baterii silników (5–35 V; 4×AA ≈ 6 V, optymalnie 7,4–12 V). **Spadek ~2 V zanim dotrze na `OUT1–4`!** |
| `GND` | Masa | Minus baterii **ORAZ** `GND` Arduino Uno (obowiązkowo!). |
| `+5V` | Wyj./Wej. zasilania | Przy założonej zworce `5V_EN`: wyjście 5 V z 78M05 (stabilne dopiero przy `VMS ≥ 7 V`!). Przy zdjętej `5V_EN` (wymagane dla `VMS > 12 V`): tutaj trzeba podać zewnętrzne 5 V dla logiki L298N. |
| Zworka `5V_EN` | Konfiguracja | **Zostaw założoną** dla 4×AA / 2S / 9 V / 12 V. **Zdejmij natychmiast**, jeśli podasz `VMS > 12 V`, bo spalisz stabilizator 78M05! |
| Zworki `ENA` / `ENB` | Wejścia Enable / PWM | **Zostaw założone** w Lekcjach 02–03 (zwierają wejścia do 5 V = 100% mocy). Zdejmiemy je w Lekcji 04, aby podpiąć `D5` / `D6` (PWM). |
| `IN1`, `IN2`, `IN3`, `IN4` | Wejścia logiczne (5 V) | Wysoka impedancja (pobierają <1 mA z pinów Uno!). |
| `OUT1`, `OUT2` | Wyjście mocy A | Lewa para silników TT (równolegle). |
| `OUT3`, `OUT4` | Wyjście mocy B | Prawa para silników TT (równolegle). |

## Przepływ sygnałów i zasilania

```mermaid
flowchart LR
  BAT["Koszyk 4xAA (~6 V)<br/>battery-holder-4aa"] -->|"Czerwony (+) -> VMS"| L298["Sterownik L298N<br/>5V_EN=ON, zworki ENA/ENB ON"]
  BAT -->|"Czarny (-) -> GND"| L298
  UNO["Arduino Uno R3<br/>(USB 5 V)"] -->|"D4->IN1, D7->IN2"| L298
  UNO -->|"D8->IN3, D12->IN4"| L298
  UNO <-->|"Wspólne GND"| L298
  L298 -->|"OUT1/OUT2 (~4 V)"| ML["Lewa para (FL // RL)"]
  L298 -->|"OUT3/OUT4 (~4 V)"| MR["Prawa para (FR // RR)"]
```

## Okablowanie (bezkonfliktowa mapa pinów)

> **Ważne:** Podczas podłączania przewodów odłącz USB i wyłącz koszyk baterii!

| Zacisk / pin L298N | Połączenie | Uwagi |
|--------------------|------------|-------|
| `OUT1` | Przód-Lewy czerwony + Tył-Lewy czerwony | Skręć żyły razem przed dokręceniem śrubki |
| `OUT2` | Przód-Lewy czarny + Tył-Lewy czarny | Zamień `OUT1`/`OUT2`, jeśli lewa strona kręci w tył |
| `OUT3` | Przód-Prawy czerwony + Tył-Prawy czerwony | Skręć żyły razem przed dokręceniem |
| `OUT4` | Przód-Prawy czarny + Tył-Prawy czarny | Zamień `OUT3`/`OUT4`, jeśli prawa strona kręci w tył |
| `VMS` (`+12V`) | Koszyk 4×AA czerwony (`+`) | Nigdy nie odwracaj polaryzacji! |
| `GND` | Koszyk 4×AA czarny (`−`) **ORAZ** Uno `GND` | Dwa przewody pod jednym zaciskiem śrubowym |
| `+5V` | **Zostaw niepodłączony** | Uno zasilamy w tej lekcji z USB |
| Zworka `5V_EN` | **Założona (ON)** | Zasila wewnętrzną logikę układu L298N |
| Zworki `ENA` / `ENB` | **Założone (ON)** | Pełna prędkość na start; zdejmiemy w Lekcji 04 |
| `IN1` | Uno **`D4`** | Kierunek lewej strony A |
| `IN2` | Uno **`D7`** | Kierunek lewej strony B |
| `IN3` | Uno **`D8`** | Kierunek prawej strony A |
| `IN4` | Uno **`D12`** | Kierunek prawej strony B |

## Schemat ideowy

![Schemat ideowy — Lekcja 02 — Silniki TT i sterownik L298N (podwójny mostek H)](../images/schematics/pl/02-l298n-schematic.png)

## Szkic testowy na podstawce (koła w powietrzu!)

Postaw podwozie na pudełku lub rolce taśmy, aby **wszystkie cztery opony swobodnie wisiały w powietrzu**. Wgraj szkic przez USB, otwórz **Serial Monitor (9600 baud)** i dopiero wtedy włącz koszyk 4×AA.

```cpp
// Lesson 02 - L298N motor channel & direction bench test
// Conflict-free pin map (ENA/ENB jumpers stay installed for this lesson)
const int IN1 = 4;   // Left channel A
const int IN2 = 7;
const int IN3 = 8;   // Right channel B
const int IN4 = 12;

void stopAll() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void leftForward()  { digitalWrite(IN1, HIGH); digitalWrite(IN2, LOW);  }
void leftReverse()  { digitalWrite(IN1, LOW);  digitalWrite(IN2, HIGH); }
void rightForward() { digitalWrite(IN3, HIGH); digitalWrite(IN4, LOW);  }
void rightReverse() { digitalWrite(IN3, LOW);  digitalWrite(IN4, HIGH); }

void setup() {
  Serial.begin(9600);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  stopAll();
  Serial.println("L298N bench test starting in 2 s (keep wheels off desk)...");
  delay(2000);
}

void loop() {
  Serial.println("1. LEFT FORWARD");
  leftForward();
  delay(1500);
  stopAll();
  delay(800);

  Serial.println("2. LEFT REVERSE");
  leftReverse();
  delay(1500);
  stopAll();
  delay(800);

  Serial.println("3. RIGHT FORWARD");
  rightForward();
  delay(1500);
  stopAll();
  delay(800);

  Serial.println("4. RIGHT REVERSE");
  rightReverse();
  delay(1500);
  stopAll();
  delay(2000);
}
```

## Ustalenie właściwego kierunku obrotów (nie pomijaj!)

Patrz na Serial Monitor i obserwuj koła z góry (przód pojazdu skierowany od Ciebie):
- **Jeśli Przód-Lewy i Tył-Lewy kręcą się w PRZECIWNYCH kierunkach:** przewody jednego z silników są odwrócone! Wyłącz zasilanie i zamień miejscami przewody **tylko tego** silnika, który kręci się źle.
- **Jeśli OBA lewe koła kręcą się w tył przy komunikacie `"1. LEFT FORWARD"`:** wyłącz zasilanie i zamień całe wiązki między zaciskami `OUT1` i `OUT2` na L298N.
- Powtórz dokładnie to samo sprawdzenie dla prawej strony (`OUT3`/`OUT4`).
- Po tym kroku **wszystkie szkice w Lekcjach 04–09 będą automatycznie jechać we właściwym kierunku!**

## Na co uważać (częste błędy)

- **Czerwona dioda na L298N nie świeci:** odwrotnie włożone baterie, rozładowane ogniwa, wyłącznik na OFF albo luźny przewód w `VMS`/`GND`.
- **Dioda na L298N świeci, Serial Monitor drukuje etapy, ale silniki stoją:**
  1. Brak przewodu wspólnej masy `GND` między L298N a Arduino Uno!
  2. Zdjęte zworki `ENA` / `ENB` (niepodłączone wejścia Enable blokują wyjścia!).
- **Radiator parzy po kilku sekundach:** natychmiast wyłącz zasilanie! Sprawdź, czy pojedynczy drucik linki nie zwiera `OUT1` z `OUT2` albo `VMS` z `GND`. Lekko ciepły radiator podczas jazdy jest normalny, gorący oznacza zwarcie.
- **Auto zjeżdża z biurka i wyrywa kabel USB:** na biurku zawsze testuj na podstawce!

## Weryfikacja

- [ ] `"1. LEFT FORWARD"` kręci **oboma** lewymi kołami do przodu (góra opony przesuwa się w stronę przodu auta).
- [ ] `"2. LEFT REVERSE"` kręci **oboma** lewymi kołami w tył.
- [ ] `"3. RIGHT FORWARD"` kręci **oboma** prawymi kołami do przodu.
- [ ] `"4. RIGHT REVERSE"` kręci **oboma** prawymi kołami w tył.
- [ ] Podczas przerw wszystkie koła zatrzymują się zdecydowanie, a radiator L298N jest chłodny lub lekko ciepły.

## Dalej

[Lekcja 03 — Nakładka Sensor Shield V5.0](03-sensor-shield-v5.md)
