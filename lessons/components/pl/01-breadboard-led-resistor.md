# Lekcja 01 — Płytka stykowa, LED i rezystor szeregowy

| Pole | Wartość |
|------|---------|
| **Stage** | Fundamentals |
| **Etap (PL)** | Podstawy |
| **Status** | Ready |
| **Parts focus** | `breadboard`, `led-5mm` (lub LED kolorowe), `resistor-220`, `jumper-wires` |

## Podgląd komponentów

| <img src="../../../inventory/images/breadboard.jpg" width="110" alt="breadboard" /> | <img src="../../../inventory/images/led-5mm.jpg" width="110" alt="led-5mm" /> | <img src="../../../inventory/images/resistor-220.jpg" width="110" alt="resistor-220" /> | <img src="../../../inventory/images/jumper-wires.jpg" width="110" alt="jumper-wires" /> |
|:---:|:---:|:---:|:---:|
| `breadboard` | `led-5mm` | `resistor-220` | `jumper-wires` |

## Cel

Zbudować działający obwód LED na płytce stykowej z rezystorem szeregowym — zrozumieć rzędy, szyny zasilania, polaryzację LED i po co jest rezystor — zanim napiszesz jakikolwiek firmware.

## Kryteria sukcesu

- [ ] Potrafisz wyjaśnić, które otwory na breadboardzie są połączone (ten sam rząd vs szyna zasilania).
- [ ] Rozpoznajesz anodę i katodę LED oraz podłączysz diodę tak, by świeciła (nie odwrotnie).
- [ ] Dobierzesz rezystor ~220 Ω do dema LED na 5 V i w przybliżeniu powiesz dlaczego (ograniczenie prądu do ~10–20 mA).
- [ ] LED świeci stale ze źródła 5 V (Uno `5V`/`GND` lub równoważne) bez uruchomionego szkicu na MCU.

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> | 1 | Płytka stykowa (solderless) | `breadboard` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/led-5mm-red.jpg" width="48" alt="led-5mm-red" /> | 1 | LED 5 mm (dowolny kolor) | `led-5mm` lub `led-5mm-red` / `led-5mm-green` / … |
| <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Rezystor 220 Ω | `resistor-220` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | kilka | Przewody połączeniowe | `jumper-wires` |
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 (jako zasilanie 5 V) | `arduino-uno-r3` |
| <img src="../../../inventory/images/usb-cable-uno.jpg" width="48" alt="usb-cable-uno" /> | 1 | Kabel USB | `usb-cable-uno` |

Zasil szyny z pinów Uno **5V** i **GND** przy podłączonym USB. W tej lekcji nie musisz wgrywać szkicu.

## Wymagania wstępne

Brak — pierwsza lekcja w tym torze.

## Pojęcia

### Płytka stykowa (breadboard)

- **Paski zaciskowe** (obszar główny): zwykle pięć otworów w literowanym rzędzie (`a`–`e` lub `f`–`j`) łączy jeden metalowy klips. Różne rzędy są odizolowane.
- **Szyny zasilania** (długie `+` / `-`): otwory wzdłuż jednej kolorowej linii są połączone. Jedna szyna na 5 V, druga na GND.
- Nigdy nie zwierać 5 V bezpośrednio z GND.

### LED

- **Anoda** (dłuższa nóżka, albo strona przeciwna do spłaszczenia obudowy) → w stronę dodatnią obwodu.
- **Katoda** (krótsza nóżka / spłaszczenie) → w stronę GND.
- LED to dioda: odwrotna polaryzacja → prawie nie świeci (przy małym prądzie zwykle nieszkodliwe; i tak używaj rezystora).

### Rezystor szeregowy (prawo Ohma, w przybliżeniu)

Na 5 V przy typowej czerwonej/zielonej LED (~2 V spadku) i celu ~15 mA:

`R ≈ (5 V − Vf) / I ≈ 3 V / 0.015 A ≈ 200 Ω`

Rezystor **220 Ω** (`resistor-220`) to bezpieczny domyślny wybór z kitu. Bez rezystora prąd może skoczyć i uszkodzić LED albo pin zasilania.

## Okablowanie

![Schemat: płytka stykowa, LED 5 mm i rezystor 220 Ohm](../images/wiring/01-breadboard-led-resistor.svg)

| Źródło | Część | Uwagi |
|--------|-------|-------|
| Uno `5V` | Szyna `+` na breadboardzie | Czerwony jumper |
| Uno `GND` | Szyna `-` | Czarny jumper |
| Szyna `+` | Jeden koniec 220 Ω | Ograniczenie prądu |
| Drugi koniec 220 Ω | Anoda LED | Ten sam rząd co koniec rezystora |
| Katoda LED | Szyna `-` (GND) | Zamyka obwód |

Kolejność może też być `5V → anoda LED → rezystor → GND`; obie kolejności szeregowe są OK. Rezystor zawsze w szeregu z LED.

## Schemat ideowy

![Schemat ideowy — Lekcja 01 — Płytka stykowa, LED i rezystor szeregowy](../images/schematics/pl/01-breadboard-led-resistor.png)

## Minimalny szkic

Bez firmware. Zostaw Uno bez programu (albo zignoruj to, co już jest wgrane). Liczy się tylko zasilanie USB + okablowanie `5V`/`GND`.

## Częste błędy

- Zmostkowanie sąsiednich rzędów przez wygiętą nóżkę lub zły otwór — LED nie świeci.
- LED odwrotnie — zamień anodę z katodą.
- Brak rezystora — zawsze ograniczaj prąd szeregowo.
- Zła połowa szyny (niektóre płytki mają przerwę na środku) — zmostkuj przerwę lub wbij się w zasilaną połowę.

## Weryfikacja

1. Podłącz USB do Uno.
2. LED świeci ciągle (stałe światło, nie miga — chyba że masz płytkę z własnym blinkerem).
3. Dotyk: rezystor może być lekko ciepły; nie powinien być gorący. Jeśli jest gorący albo LED jest ekstremalnie jasna — odłącz i sprawdź wartość rezystora.

## Dalej

1. [02 — Miganie wyjścia cyfrowego](02-digital-output-blink.md) — ta sama LED sterowana z GPIO kodem.
2. Później: ściemnianie PWM i RGB (etap Outputs).
3. Później: diody statusu w robotach i stacjach pogodowych (Integration).

---

### Pomiary

| Wielkość | Typowa wartość |
|----------|----------------|
| Zasilanie | 5 V |
| Napięcie przewodzenia LED Vf | ~1.8–3.2 V (zależnie od koloru) |
| Docelowy prąd | ~10–20 mA |
| R szeregowy | 220 Ω — domyślny z kitu |

Jeśli masz multimetr: zmierz napięcie na rezystorze (ok. `I × R`) i upewnij się, że prąd jest w dziesiątkach mA, nie w setkach.

### Wskazówki pod projekty końcowe

Diody wskaźnikowe pojawiają się w prawie każdym projekcie: zasilanie OK, Wi-Fi połączone, przeszkoda, wybrany tryb robota lub stacji.

### Zobacz też

Opcjonalnie później: [projects/00-blink](../../../projects/00-blink/) (miganie w firmware — lekcja 02).

---

**Dostępne też:** [English](../en/01-breadboard-led-resistor.md)
