#!/usr/bin/env python3
"""
Localizes all 10 Kit 03 4WD explanatory SVG diagrams into Polish.

Reads:  lessons/kit-03-4wd/images/NN-*.svg (English source diagrams)
Writes: lessons/kit-03-4wd/images/pl/NN-*.svg (Polish diagrams)

Preserves all geometry, colors, part IDs (from inventory/parts.yaml), pin names,
and technical identifiers while translating all titles, subtitles, legends,
annotations, tables, and warnings into idiomatic Polish.

Usage:
    python3 scripts/localize-kit03-svgs.py
"""
from __future__ import annotations

import glob
import os
import re
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DIR = os.path.join(ROOT, "lessons", "kit-03-4wd", "images")
DST_DIR = os.path.join(SRC_DIR, "pl")

KIT3_SVG_PL: dict[str, str] = {
    # --- 00-power-architecture.svg ---
    "Kit 03 (4WD) — Power Architecture & Voltage-Drop Map": "Kit 03 (4WD) — Architektura zasilania i mapa spadków napięć",
    "Separate high-current motor power from 5 V MCU logic, and ALWAYS tie all GND lines together.": "Oddziel zasilanie silników od logiki 5 V MCU i ZAWSZE połącz wszystkie masy (GND) razem.",
    "4xAA Battery Pack": "Koszyk 4xAA (baterie)",
    "Alkaline: ~6.0 V fresh (4.8 V loaded)": "Alkaliczne: ~6,0 V nowe (4,8 V pod obc.)",
    "NiMH: ~4.8 V nominal": "NiMH: ~4,8 V nominalnie",
    "High current: motors only!": "Duży prąd: tylko silniki!",
    "L298N Dual H-Bridge Driver": "Podwójny mostek H L298N",
    "Internal voltage drop: ~1.8 - 2.5 V": "Wewn. spadek napięcia: ~1,8 - 2,5 V",
    "6.0 V in  ->  ~3.8 - 4.2 V at motors": "6,0 V na wej. -> ~3,8 - 4,2 V na silnikach",
    "78M05 onboard 5 V reg needs >= 7 V!": "Stabilizator 78M05 wymaga >= 7 V!",
    "5V_EN jumper: ON if VMS <= 12 V": "Zworka 5V_EN: ZAŁ., gdy VMS <= 12 V",
    "At 4xAA (~6 V), +5V out sags < 4.5 V!": "Przy 4xAA (~6 V) wyjście +5V spada < 4,5 V!",
    "4x TT Gear Motors (3-6 V)": "4x Silniki z przekładnią TT (3-6 V)",
    "gear-motor-tt (2x Left // 2x Right)": "gear-motor-tt (2x Lewe // 2x Prawe)",
    "OUT1/OUT2 -> Left pair (parallel)": "OUT1/OUT2 -> Lewa para (równolegle)",
    "OUT3/OUT4 -> Right pair (parallel)": "OUT3/OUT4 -> Prawa para (równolegle)",
    "Stall: 0.8-1.5 A EACH (3-6 A total!)": "Zablok.: 0,8-1,5 A KAŻDY (3-6 A razem!)",
    "Logic Power (MCU)": "Zasilanie logiki (MCU)",
    "Bench test: USB 5 V (500 mA)": "Test na biurku: USB 5 V (500 mA)",
    "Floor test (safe): 9 V on VIN/barrel": "Jazda (bezpieczna): 9 V na VIN/gniazdo DC",
    "(battery-snap-9v from kit-01)": "(battery-snap-9v z kit-01)",
    "Upgrade: 2S Li-ion + MP1584": "Rozbudowa: 2S Li-ion + MP1584",
    "(buck-mp1584 set to 5.0 V)": "(buck-mp1584 ustawione na 5,0 V)",
    "GPIO safe max: 20 mA / pin (40 mA abs)": "Limit GPIO: 20 mA / pin (40 mA maks.)",
    "VIN / Barrel jack: 7-12 V regulated -> 5 V": "VIN / Gniazdo DC: 7-12 V -> stabilne 5 V",
    "SHIELD TRAP: Blue terminal + SEL jumper!": "PUŁAPKA SHIELDA: Niebieski zacisk + zworka SEL!",
    "SEL ON  = V pins tied to Uno 5V (max 5.0 V!)": "SEL ZAŁ. = piny V połączone z Uno 5V (max 5 V!)",
    "SEL OFF = V pins fed ONLY by blue terminal": "SEL ZDJĘTA = piny V TYLKO z niebieskiego zacisku",
    "5 V Sensors & Pan Servo": "Czujniki 5 V i serwo głowicy",
    "servo-sg90 (100-700 mA spikes!)": "servo-sg90 (skoki 100-700 mA!)",
    "All connect to Shield G-V-S rows.": "Wszystkie podłączone do szyn G-V-S shielda.",
    "Servo spikes can reset Uno on weak USB!": "Skoki prądu serwa mogą zresetować Uno na USB!",
    "GOLDEN RULE: Common Ground (GND) Star Bus": "ZŁOTA ZASADA: Wspólna szyna masy (GND)",
    "Without a shared GND wire between L298N and Arduino, 5 V logic signals (IN1-IN4, ENA/ENB) have no reference and motors will twitch or ignore commands.": "Bez wspólnego przewodu GND między L298N a Arduino sygnały logiki 5 V (IN1-IN4, ENA/ENB) nie mają odniesienia i silniki drgają lub stoją.",
    "Signal": "Sygnał",

    # --- 01-chassis-layout.svg ---
    "Lesson 01 — 4WD Mechanical Layout (Lower Deck vs Upper Deck)": "Lekcja 01 — Rozmieszczenie mechaniczne 4WD (Dolna vs Górna płyta)",
    "Top-down placement blueprint: keep heavy parts centered, route Left/Right motor wires separately.": "Widok z góry: trzymaj ciężkie elementy blisko środka, prowadź przewody L/P osobno.",
    "LOWER DECK (Motors + L298N + IR)": "DOLNA PŁYTA (Silniki + L298N + IR)",
    "^ FRONT ^": "^ PRZÓD ^",
    "FL TT": "LP TT",
    "FR TT": "PP TT",
    "RL TT": "LT TT",
    "RR TT": "PT TT",
    "Center": "Środek",
    "UPPER DECK (Uno + Shield + Pan + Battery)": "GÓRNA PŁYTA (Uno + Shield + Głowica + Baterie)",
    "USB port -> side/rear": "Port USB -> bok/tył",
    "Easy cable access!": "Łatwy dostęp do kabla!",
    "4xAA Holder": "Koszyk 4xAA",
    "Switch accessible at rear": "Włącznik dostępny z tyłu",
    "Assembly Tips That Prevent Pain Later:": "Wskazówki montażowe, które oszczędzą kłopotów:",
    "1. Peel brown protective paper off acrylic BEFORE bolting parts — and never over-tighten M3 nuts (acrylic cracks easily).": "1. Zdejmij brązowy papier ochronny z akrylu PRZED skręcaniem — i nie dokręcaj śrub M3 na siłę (akryl pęka).",
    "2. Wire orientation: orient FL+RL and FR+RR motors symmetrically so both motors on a side spin in the SAME direction.": "2. Orientacja przewodów: ułóż silniki LP+LT oraz PP+PT symetrycznie, by koła po jednej stronie kręciły się ZGODNIE.",
    "3. Encoder discs (encoder-disc-tt): leave them off for now unless installing optical-break sensors later — they rub if misaligned.": "3. Tarcze enkodera (encoder-disc-tt): odłóż na później, jeśli nie montujesz transoptorów — źle ustawione ocierają.",

    # --- 02-l298n-hbridge-wiring.svg ---
    "Lesson 02 — L298N Dual H-Bridge Pinout, Wiring & Truth Table": "Lekcja 02 — Podwójny mostek H L298N: wyprowadzenia, połączenia i tabela prawdy",
    "Left motors parallel on OUT1/OUT2 (Channel A), Right motors parallel on OUT3/OUT4 (Channel B).": "Lewe silniki równolegle na OUT1/OUT2 (Kanał A), prawe równolegle na OUT3/OUT4 (Kanał B).",
    "Left Pair (CH A)": "Lewa para (CH A)",
    "Front Left": "Lewy przód",
    "Rear Left": "Lewy tył",
    "Right Pair (CH B)": "Prawa para (CH B)",
    "Front Right": "Prawy przód",
    "Rear Right": "Prawy tył",
    "Power Connections": "Połączenia zasilania",
    "VMS (+12V) <- 4xAA Red (+)": "VMS (+12V) <- 4xAA Czerwony (+)",
    "GND        <- 4xAA Black (-)": "GND        <- 4xAA Czarny (-)",
    "+5V pin    <- Leave open on 4xAA": "Pin +5V    <- Zostaw wolny na 4xAA",
    "5V_EN jumper ON: uses onboard 78M05": "Zworka 5V_EN ZAŁ.: używa wewn. 78M05",
    "(safe up to 12 V). Remove if VMS > 12 V": "(bezpieczne do 12 V). Zdejmij dla VMS > 12 V",
    "and feed external 5 V into +5V pin.": "i podaj zewnętrzne 5 V na pin +5V.",
    "Conflict-Free Uno Pin Map": "Bezkonfliktowa mapa pinów Uno",
    "ENA  -> D5 (PWM Timer0)  Left Speed": "ENA  -> D5 (PWM Timer0)  Prędkość L",
    "IN1  -> D4               Left Dir A": "IN1  -> D4               Kierunek L A",
    "IN2  -> D7               Left Dir B": "IN2  -> D7               Kierunek L B",
    "IN3  -> D8               Right Dir A": "IN3  -> D8               Kierunek P A",
    "IN4  -> D12              Right Dir B": "IN4  -> D12              Kierunek P B",
    "ENB  -> D6 (PWM Timer0)  Right Speed": "ENB  -> D6 (PWM Timer0)  Prędkość P",
    "Lesson 02: ENA/ENB jumpers ON. Lesson 04: remove for PWM.": "Lekcja 02: zworki ENA/ENB ZAŁ. Lekcja 04: zdejmij dla PWM.",
    "Inside 1 H-Bridge Channel": "Wnętrze 1 kanału mostka H",
    "S1+S4 = Fwd": "S1+S4 = Przód",
    "S3+S2 = Rev": "S3+S2 = Tył",
    "Channel Truth Table": "Tabela prawdy kanału",
    "EN   IN1  IN2  | Behavior": "EN   IN1  IN2  | Zachowanie",
    "LOW   X    X   | Coast (freewheel)": "LOW   X    X   | Luz (wybieg)",
    "HIGH HIGH LOW  | Forward (100%)": "HIGH HIGH LOW  | Przód (100%)",
    "PWM  HIGH LOW  | Forward (speed)": "PWM  HIGH LOW  | Przód (reg. PWM)",
    "HIGH LOW  HIGH | Reverse (100%)": "HIGH LOW  HIGH | Tył (100%)",
    "HIGH LOW  LOW  | Fast Brake": "HIGH LOW  LOW  | Szybki hamulec",
    "HIGH HIGH HIGH | Fast Brake": "HIGH HIGH HIGH | Szybki hamulec",
    "Swap OUT1/OUT2 wires if side spins backwards.": "Zamień przewody OUT1/OUT2, jeśli strona kręci odwrotnie.",

    # --- 03-sensor-shield-v5-map.svg ---
    "Lesson 03 — Arduino Sensor Shield V5.0 Pinout & Course Pin Map": "Lekcja 03 — Nakładka Sensor Shield V5.0: rozkład pinów i mapa kursu",
    "Every Uno digital (D0-D13) and analog (A0-A5) pin gets its own G (GND), V (5V), S (Signal) 3-pin column.": "Każdy pin cyfrowy (D0-D13) i analogowy (A0-A5) ma własną 3-pinową kolumnę: G (GND), V (5V), S (Sygnał).",
    "Arduino Sensor Shield V5.0 (Top View)": "Arduino Sensor Shield V5.0 (Widok z góry)",
    "DIGITAL G-V-S HEADERS (D13 down to D0)": "ZŁĄCZA CYFROWE G-V-S (od D13 do D0)",
    "BLUE PWR": "ZACISK PWR",
    "5.0 V MAX!": "MAX 5,0 V!",
    "Jumper": "Zworka",
    "ANALOG G-V-S (A0 - A5)": "ANALOGOWE G-V-S (A0 - A5)",
    "Course Pin Assignments": "Przypisanie pinów w kursie",
    "D9              -> SG90 Servo (Timer1)": "D9              -> Serwo SG90 (Timer1)",
    "A0 / A1 / A2    -> IR Line L / C / R": "A0 / A1 / A2    -> Linia IR L / Ś / P",
    "Reserved FREE for Upgrades:": "Zarezerwowane WOLNE na rozbudowę:",
    "D2 / D3 (INT)   -> Encoders / IR Remote": "D2 / D3 (INT)   -> Enkodery / Pilot IR",
    "A3 / D13        -> Buzzer / LEDs": "A3 / D13        -> Brzęczyk / Diody LED",
    "* = Hardware PWM on Timer0 (unaffected by Servo.h!)": "* = Sprzętowy PWM na Timer0 (bez konfliktu z Servo.h!)",
    "CRITICAL WARNING — Blue Screw Terminal & SEL Jumper Rules": "KRYTYCZNE OSTRZEŻENIE — Zasady niebieskiego zacisku i zworki SEL",
    "1. NEVER connect the 4xAA (~6 V) or 9 V battery pack to the Sensor Shield V5 blue terminal with SEL installed — it feeds >5 V directly into the Uno 5V rail!": "1. NIGDY nie podłączaj pakietu 4xAA (~6 V) ani 9 V do niebieskiego zacisku z założoną zworką SEL — poda >5 V prosto na szynę 5V Uno!",
    "2. SEL ON (default, no blue terminal wire): Shield V pins draw 5 V from the Arduino Uno (good for HC-SR04 + IR sensors; watch SG90 current spikes).": "2. SEL ZAŁ. (domyślnie, zacisk pusty): piny V pobierają 5 V z Uno (OK dla HC-SR04 + IR; uważaj na skoki prądu serwa SG90).",
    "3. SEL OFF + regulated 5.0 V (e.g. MP1584 buck) into blue terminal: feeds V pins (SG90 + sensors) independently from Uno 5V while keeping common GND.": "3. SEL ZDJĘTA + stabilne 5,0 V (np. MP1584) na niebieski zacisk: zasila piny V (SG90 + czujniki) osobno od 5V Uno przy wspólnym GND.",
    "4. L298N IN1-IN4 & ENA/ENB connect ONLY to Shield S pins (+ 1 common GND wire to G) — do NOT plug L298N into V!": "4. Piny L298N IN1-IN4 i ENA/ENB podłączaj TYLKO do pinów S shielda (+ 1 wspólny GND do G) — NIE podłączaj L298N do V!",

    # --- 04-differential-steering-pwm.svg ---
    "Lesson 04 — Differential Steering & PWM Speed Control (ENA / ENB)": "Lekcja 04 — Sterowanie różnicowe i regulacja prędkości PWM (ENA / ENB)",
    "No mechanical steering rack: turning is achieved by varying speed or direction of Left vs Right wheel pairs.": "Brak mechanizmu skrętu: zakręcanie polega na różnicowaniu prędkości lub kierunku lewej i prawej strony.",
    "1. Forward": "1. Jazda prosto",
    "L: FWD (180)": "L: PRZÓD (180)",
    "R: FWD (180)": "P: PRZÓD (180)",
    "2. Pivot Left": "2. Obrót w lewo",
    "L: REV (180)": "L: TYŁ (180)",
    "3. Pivot Right": "3. Obrót w prawo",
    "R: REV (180)": "P: TYŁ (180)",
    "4. Smooth Arc (PWM)": "4. Płynny łuk (PWM)",
    "L: FWD (210) fast": "L: PRZÓD (210) szybko",
    "R: FWD (110) slow": "P: PRZÓD (110) wolniej",
    "How PWM on ENA (D5) / ENB (D6) Controls Speed — analogWrite(pin, 0..255)": "Jak PWM na ENA (D5) / ENB (D6) reguluje prędkość — analogWrite(pin, 0..255)",
    "Arduino switches ENA/ENB rapidly at ~980 Hz (Timer0). The motor integrates the pulses into an average voltage.": "Arduino przełącza ENA/ENB z częstotliwością ~980 Hz (Timer0), a silnik uśrednia impulsy do napięcia efektywnego.",
    "Often stalls/whines (deadzone under load on 4xAA!)": "Często stoi/piszczy (strefa martwa pod obciążeniem na 4xAA!)",
    "Sweet spot for controlled indoor cruising & line tracking": "Optymalny zakres do płynnej jazdy i śledzenia linii w pokoju",
    "Full speed (= same as ENA/ENB jumpers installed)": "Pełna prędkość (= tak samo jak z założonymi zworkami ENA/ENB)",

    # --- 05-hcsr04-timing-cone.svg ---
    "Lesson 05 — HC-SR04 Ultrasonic Sensor: Timing, Cone & Reflections": "Lekcja 05 — Czujnik ultradźwiękowy HC-SR04: przebiegi, stożek i odbicia",
    "Wiring: VCC -> 5V (V), GND -> G, TRIG -> D10 (S), ECHO -> D11 (S). Speed of sound ~343 m/s (0.0343 cm/us).": "Połączenia: VCC -> 5V (V), GND -> G, TRIG -> D10 (S), ECHO -> D11 (S). Prędkość dźwięku ~343 m/s (0,0343 cm/us).",
    "Signal Timing Diagram (1 Measurement Cycle)": "Przebieg czasowy sygnałów (1 cykl pomiaru)",
    "8 ultrasonic pulses": "8 impulsów 40 kHz",
    "t = round-trip duration (us)": "t = czas przelotu tam i z powrotem (us)",
    "distance_cm = (t_us * 0.0343) / 2  ~=  t_us / 58.3   (wait >= 60 ms between pings)": "odleglosc_cm = (t_us * 0,0343) / 2  ~=  t_us / 58,3   (odstęp >= 60 ms między pomiarami)",
    "Detection Cone (~15 deg) & Limits": "Stożek detekcji (~15°) i ograniczenia",
    "~15 deg cone": "stożek ~15°",
    "Flat solid target": "Płaska twarda przeszkoda",
    "Real-World Traps & Why Readings Sometimes Glitch": "Pułapki w praktyce — dlaczego pomiary czasem przekłamują",
    "1. Angled smooth walls (> 30-45 deg): sound bounces AWAY like a billiard ball -> sensor sees timeout (0) or false far distance.": "1. Gładkie ściany pod kątem (> 30-45°): fala odbija się w bok jak kula bilardowa -> czujnik widzi timeout (0) lub zawyża wynik.",
    "2. Soft materials (curtains, pillows, clothes, carpet): absorb 40 kHz waves -> obstacle may look invisible until collision.": "2. Miękkie materiały (zasłony, poduszki, ubrania, dywan): pochłaniają falę 40 kHz -> przeszkoda bywa niewidoczna aż do zderzenia.",
    '3. Ping too fast (< 50-60 ms): late echo from the PREVIOUS pulse hits the receiver and creates fake close readings ("ghost echoes").': '3. Zbyt częste pomiary (< 50-60 ms): spóźnione echo z POPRZEDNIEGO impulsu trafia do odbiornika („fałszywe echa” z bliska).',
    "4. Timeout handling: always pass a timeout to pulseIn(ECHO, HIGH, 30000UL) (~5 m max), otherwise Uno freezes for 1 full second!": "4. Limit czasu (timeout): zawsze podawaj pulseIn(ECHO, HIGH, 30000UL) (~5 m maks.), inaczej Uno zawiesza się na pełną 1 sekundę!",
    "5. 5 V sensor: ECHO outputs 5 V. Safe on Arduino Uno (5 V), but NEVER wire ECHO directly to a 3.3 V ESP32 without a voltage divider!": "5. Czujnik 5 V: pin ECHO podaje 5 V. Bezpieczne na Arduino Uno (5 V), ale NIGDY nie podłączaj bezpośrednio do ESP32 3,3 V bez dzielnika!",

    # --- 06-sg90-pan-pwm-geometry.svg ---
    "Lesson 06 — Micro Servo SG90: 50 Hz PWM Control & Pan Geometry": "Lekcja 06 — Mikroserwo SG90: sterowanie PWM 50 Hz i geometria głowicy",
    "Plug SG90 3-pin connector directly onto Sensor Shield V5 column D9: Brown=G, Red=V (5V), Orange=S.": "Wepnij wtyk 3-pin SG90 prosto w kolumnę D9 na Sensor Shield V5: Brązowy=G, Czerwony=V (5V), Pomarańczowy=S.",
    "50 Hz Servo Control Signal (Period = 20 ms)": "Sygnał sterujący serwa 50 Hz (Okres = 20 ms)",
    "Unlike motor PWM (duty cycle = speed), servo pulse WIDTH sets target ANGLE:": "W przeciwieństwie do PWM silników, SZEROKOŚĆ impulsu serwa wyznacza zadany KĄT:",
    "0 deg (Right)": "0° (Prawo)",
    "~1.0 ms pulse": "impuls ~1,0 ms",
    "90 deg (Center)": "90° (Środek)",
    "~1.5 ms pulse": "impuls ~1,5 ms",
    "180 deg (Left)": "180° (Lewo)",
    "~2.0 ms pulse": "impuls ~2,0 ms",
    "20 ms period (50 Hz)": "Okres 20 ms (50 Hz)",
    "Wires:  Brown = GND (G)  |  Red = 5V (V)  |  Orange = Signal (S on D9)": "Przewody: Brązowy = GND (G) | Czerwony = 5V (V) | Pomarańczowy = Sygnał (S na D9)",
    "Top-Down Pan Sweep Angles (Avoid 0/180 Hard Stops!)": "Kąty skanowania z góry (Unikaj oporów 0°/180°!)",
    "CAR FRONT": "PRZÓD AUTA",
    "90 deg (FWD)": "90° (PROSTO)",
    "150 deg (LEFT)": "150° (LEWO)",
    "30 deg (RIGHT)": "30° (PRAWO)",
    "Step 1: Run pan.write(90) BEFORE screwing horn onto shaft!": "Krok 1: Uruchom pan.write(90) PRZED przykręceniem orczyka!",
    "Step 2: Use 30..150 deg so wires never twist or hit end-stops.": "Krok 2: Używaj zakresu 30..150°, by nie skręcać kabli i nie dobijać oporów.",
    "Two Crucial SG90 Rules on Arduino Uno": "Dwie kluczowe zasady dla SG90 na Arduino Uno",
    "1. TIMER1 CONFLICT: Calling Servo.attach() disables analogWrite() PWM on Uno pins D9 and D10! That is WHY this course puts Servo on D9": "1. KONFLIKT TIMER1: Wywołanie Servo.attach() wyłącza PWM analogWrite() na pinach D9 i D10! Dlatego w tym kursie serwo jest na D9,",
    "and keeps motor speed PWM (ENA/ENB) on D5 and D6 (Timer0) — zero conflict, motors + servo work together smoothly!": "a prędkość silników PWM (ENA/ENB) jest na D5 i D6 (Timer0) — zero kolizji, silniki i serwo działają razem płynnie!",
    "2. CURRENT SPIKES: SG90 draws ~100 mA idle but 500-750 mA when accelerating or hitting a mechanical stop! Weak USB or flat AA cells will reset Uno.": "2. SKOKI PRĄDU: SG90 pobiera ~100 mA w ruchu, ale aż 500-750 mA przy starcie lub blokadzie! Słabe USB lub rozładowane AA zresetują Uno.",

    # --- 07-obstacle-avoidance-scan.svg ---
    "Lesson 07 — Autonomous Obstacle Avoidance: Scan & Decision Logic": "Lekcja 07 — Autonomiczne omijanie przeszkód: skanowanie i logika decyzji",
    "Stop BEFORE scanning so ultrasonic readings are crisp; escape dead-ends by reversing + pivoting 180 deg.": "Zatrzymaj się PRZED skanowaniem dla czystych odczytów; ze ślepego zaułka wycofaj się i zawróć o 180°.",
    "Top-Down Scan Geometry": "Geometria skanowania (widok z góry)",
    "WALL / BOX": "ŚCIANA / PUDEŁKO",
    "BLOCK": "PRZESZKODA",
    "90 deg: 18 cm (STOP)": "90°: 18 cm (STOP)",
    "30 deg: 19 cm": "30°: 19 cm",
    "150 deg: 120 cm (CLEAR!)": "150°: 120 cm (WOLNE!)",
    "Choose Left": "Wybierz Lewo",
    "(left > right)": "(lewo > prawo)",
    "Dead-End Case: both Left < 25 cm AND Right < 25 cm": "Ślepy zaułek: jednocześnie Lewo < 25 cm ORAZ Prawo < 25 cm",
    "Action: reverse 350 ms, then pivot 180 deg (~700 ms), then re-scan!": "Akcja: cofnij 350 ms, obróć o 180° (~700 ms) i zeskanuj ponownie!",
    "Sense -> Decide -> Act Loop": "Pętla: Pomiar -> Decyzja -> Akcja",
    "1. CRUISE FORWARD (PWM ~170)": "1. JAZDA PROSTO (PWM ~170)",
    "Servo centered at 90 deg, ping every ~65 ms": "Serwo na środku (90°), pomiar co ~65 ms",
    "front <= THRESH_CM": "przod <= THRESH_CM",
    "2. BRAKE & STEP BACK": "2. HAMOWANIE I KROK W TYŁ",
    "stopAll(), brief reverse (180 ms) for turn clearance": "stopAll(), krótkie cofnięcie (180 ms) na miejsce do skrętu",
    "3. SCAN LEFT (150 deg) & RIGHT (30 deg)": "3. SKAN W LEWO (150°) I W PRAWO (30°)",
    "Wait 350 ms for servo to settle, take median of 3 pings": "Odczekaj 350 ms na stabilizację serwa, weź medianę z 3 pomiarów",
    "Return servo to 90 deg before driving": "Wróć serwem na 90° przed ruszeniem",
    "4. TURN TOWARD OPEN SPACE": "4. SKRĘT W STRONĘ WOLNEJ PRZESTRZENI",
    "if (left < 25 && right < 25) -> 180 deg": "if (left < 25 && right < 25) -> obrót 180°",

    # --- 08-ir-line-sensors-logic.svg ---
    "Lesson 08 — IR Line Tracking (3x TCRT5000 + LM393 Modules)": "Lekcja 08 — Śledzenie linii IR (3x moduły TCRT5000 + LM393)",
    "Wiring: Left -> A0, Center -> A1, Right -> A2 (all VCC -> 5V, GND -> G). Mount ~5-12 mm above floor.": "Połączenia: Lewy -> A0, Środkowy -> A1, Prawy -> A2 (VCC -> 5V, GND -> G). Montaż ~5-12 mm nad podłogą.",
    "How IR Reflectance + LM393 Comparator Works": "Jak działa odbicie IR i komparator LM393",
    "IR LED  |  Photo-RX": "Dioda IR | Fototranzystor",
    "LIGHT FLOOR": "JASNA PODŁOGA",
    "Strong reflection -> RX conducts": "Silne odbicie -> odbiornik przewodzi",
    "Typical DO = LOW (LED ON)*": "Zwykle DO = LOW (LED ŚWIECI)*",
    "BLACK TAPE": "CZARNA TAŚMA",
    "IR absorbed -> weak signal": "IR pochłonięte -> słaby sygnał",
    "Typical DO = HIGH (LED OFF)*": "Zwykle DO = HIGH (LED ZGASZ.)*",
    "Sensor Spacing vs Tape Width (18-25 mm tape)": "Rozstaw czujników vs szerokość taśmy (18-25 mm)",
    "Center sits ON tape while L & R sit just outside -> clean 0-1-0 centered state!": "Środkowy nad taśmą, a L i P tuż poza nią -> czysty stan wycentrowany 0-1-0!",
    "3-Sensor Steering Logic (1 = on black line, 0 = floor)": "Logika sterowania 3 czujnikami (1 = czarna linia, 0 = tło)",
    "L  C  R  | Situation            | PWM Action (Left / Right)": "L  Ś  P  | Sytuacja             | Akcja PWM (Lewa / Prawa)",
    "0  1  0  | Centered on line     | Straight  (L=165, R=165)": "0  1  0  | Na środku linii      | Prosto    (L=165, P=165)",
    "1  1  0  | Drifting right       | Soft Left (L=95,  R=170)": "1  1  0  | Znosi w prawo        | Lekko L   (L=95,  P=170)",
    "1  0  0  | Sharp left curve     | Hard Left (L=-130, R=170)": "1  0  0  | Ostry zakręt w lewo  | Ostro L   (L=-130, P=170)",
    "0  1  1  | Drifting left        | Soft Right(L=170, R=95)": "0  1  1  | Znosi w lewo         | Lekko P   (L=170, P=95)",
    "0  0  1  | Sharp right curve    | Hard Right(L=170, R=-130)": "0  0  1  | Ostry zakręt w prawo | Ostro P   (L=170, P=-130)",
    "0  0  0  | Line lost            | Recover toward lastDir, else STOP": "0  0  0  | Zgubiono linię       | Szukaj wg lastDir, lub STOP",
    "1  1  1  | Crossroad / lifted   | Slow forward or STOP": "1  1  1  | Skrzyż. / podnies.   | Wolno prosto lub STOP",
    "Calibration Checklist": "Checklista kalibracji",
    "* Polarity varies by PCB clone! Verify with": "* Polaryzacja zależy od wersji płytki! Sprawdź",
    "Serial Monitor and set LINE_IS_HIGH true/false.": "w Serial Monitorze i ustaw LINE_IS_HIGH.",
    "1. Turn blue trim pot until LED flips cleanly": "1. Kręć niebieskim potencjometrem, aż LED pewnie",
    "between your actual floor and matte black tape.": "zmienia stan między podłogą a matową czarną taśmą.",
    "2. Avoid direct sunlight (sun floods IR sensors!).": "2. Unikaj ostrego słońca (oślepia czujniki IR!).",
    "3. Glossy black tape can reflect IR — prefer": "3. Błyszcząca taśma odbija IR — wybierz matową",
    "matte black electrical tape (~20 mm wide).": "czarną taśmę izolacyjną (szer. ~20 mm).",

    # --- 09-upgrade-architecture.svg ---
    "Lesson 09 — Upgrade Roadmap Using Your Owned Inventory Parts": "Lekcja 09 — Mapa rozbudowy z części posiadanych w inwentarzu",
    "Every upgrade below uses real parts from inventory/parts.yaml and plugs into the conflict-free free pins!": "Każde ulepszenie używa realnych części z inventory/parts.yaml i pasuje w wolne, bezkonfliktowe piny!",
    "4WD Core (Lessons 00-08)": "Baza 4WD (Lekcje 00-08)",
    "3x IR Line: A0 / A1 / A2": "3x Linia IR: A0 / A1 / A2",
    "FREE: D0/D1, D2/D3, D13, A3, A4/A5": "WOLNE: D0/D1, D2/D3, D13, A3, A4/A5",
    "1. Rock-Solid Power (Priority #1)": "1. Pancerne zasilanie (Priorytet #1)",
    "7.4-9 V -> L298N VMS (full motor torque)": "7,4-9 V -> L298N VMS (pełny moment silników)",
    "MP1584 set to 5.0 V -> Shield Blue PWR": "MP1584 ustawione na 5,0 V -> Zacisk PWR",
    "(SEL OFF) -> zero SG90 brownout resets!": "(SEL ZDJĘTA) -> zero resetów od serwa SG90!",
    "2. IR Remote Control + Modes": "2. Pilot IR i przełącznik trybów",
    "Drive manually with arrow keys, adjust": "Steruj ręcznie strzałkami, reguluj prędkość",
    "PWM speed, or toggle Obstacle / Line": "PWM lub przełączaj tryb Przeszkody / Linia",
    "mode on the fly without re-uploading!": "w locie bez ponownego wgrywania kodu!",
    "3. Wheel Encoders & Odometry": "3. Enkodery kół i odometria",
    "Attach discs to rear TT shafts + slot": "Załóż tarcze na tylne osie TT + transoptor",
    "interrupter on D2 / D3 (hardware INT).": "szczelinowy na D2 / D3 (przerwania INT).",
    "Measure real RPM, drive exact distances": "Mierz realne RPM, przejeżdżaj dokładny dystans",
    "(e.g. 50 cm), and keep Left = Right speed": "(np. 50 cm) i wyrównuj prędkość Lewa = Prawa",
    "using a simple PI controller.": "prostym regulatorem PI.",
    "4. Horn, Headlights & Status LEDs": "4. Klakson, światła i diody statusu",
    "Plug buzzer on A3 (beep on obstacle/reverse)": "Podłącz brzęczyk na A3 (sygnał przeszkody/cofania)",
    "and status/brake LEDs on D13 or spare pins.": "oraz światła stop/statusu na D13 lub wolne piny.",
    "5. Straight Driving & 90 deg Turns": "5. Jazda prosto i obroty o 90°",
    "Read Z-axis yaw rate over I2C to correct": "Czytaj prędkość kątową osi Z po I2C, by",
    "drift automatically and execute crisp": "automatycznie korygować znoszenie i robić",
    "90 deg / 180 deg turns on any floor!": "precyzyjne obroty 90° / 180° na każdej podłodze!",
    "6. Live Telemetry Dashboard": "6. Ekran telemetrii na żywo",
    "Shares the same I2C bus with MPU6050!": "Współdzieli magistralę I2C z MPU6050!",
    "Display mode, distance (cm), L/C/R IR": "Wyświetlaj tryb, dystans (cm), stany L/Ś/P",
    "bits, and PWM speed without USB laptop.": "oraz PWM bez podłączania laptopa przez USB.",
    "7. Wi-Fi / Web Phone Controller": "7. Sterowanie Wi-Fi z telefonu",
    "esp32-devkit (from kit-04)": "esp32-devkit (z kit-04)",
    "Option A: ESP32 UART -> Uno COM header": "Opcja A: ESP32 UART -> złącze COM Uno",
    "(Uno stays motor controller; ESP32 = Wi-Fi).": "(Uno steruje silnikami, ESP32 daje Wi-Fi).",
    "Option B: Replace Uno with ESP32 directly": "Opcja B: Zastąp Uno płytką ESP32 bezpośrednio",
    "(WARNING: 3.3 V logic! Add voltage divider": "(UWAGA: logika 3,3 V! Dodaj dzielnik napięcia",
    "on 5 V HC-SR04 ECHO and IR pins!).": "na pinach 5 V HC-SR04 ECHO i czujnikach IR!).",
    "8. Cliff / Drop-Off & Rear Bumper": "8. Ochrona przed krawędzią i wywrotką",
    "- Point obstacle-ir downward at front edge": "- Skieruj obstacle-ir w dół z przodu auta,",
    "to stop before table drop-offs or stairs.": "aby zatrzymywać się przed schodami/krawędzią.",
    "- Add tilt-switch to cut motors if the car": "- Dodaj tilt-switch, by wyłączyć silniki,",
    "flips or gets picked up off the floor.": "gdy auto się przewróci lub zostanie podniesione.",
}

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def scale_font_if_longer(el: ET.Element, orig: str, trans: str) -> None:
    if len(trans) <= len(orig) * 1.12 or len(orig) < 6:
        return
    ratio = max(0.84, min(0.95, len(orig) / len(trans) * 1.06))
    fs = el.get("font-size")
    if fs:
        m = re.match(r"^([0-9.]+)(.*)$", fs.strip())
        if m:
            el.set("font-size", f"{float(m.group(1)) * ratio:.1f}{m.group(2)}")
            return
    style = el.get("style") or ""
    if "font-size:" in style:
        el.set(
            "style",
            re.sub(
                r"font-size:\s*([0-9.]+)",
                lambda mm: f"font-size:{float(mm.group(1)) * ratio:.1f}",
                style,
            ),
        )


def localize_svg(src_path: str, dst_path: str) -> int:
    tree = ET.parse(src_path)
    root = tree.getroot()
    translated = 0
    for el in root.iter():
        if el.tag.endswith("text") or el.tag.endswith("tspan"):
            if el.text:
                raw = el.text.strip()
                if raw in KIT3_SVG_PL:
                    pl = KIT3_SVG_PL[raw]
                    el.text = pl
                    scale_font_if_longer(el, raw, pl)
                    translated += 1
    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    xml_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=False)
    text = xml_bytes.decode("utf-8").replace("\r\n", "\n") + "\n"
    with open(dst_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return translated


def main() -> None:
    os.makedirs(DST_DIR, exist_ok=True)
    files = sorted(glob.glob(os.path.join(SRC_DIR, "[0-9][0-9]-*.svg")))
    assert len(files) == 10, f"Expected 10 Kit 03 SVGs, found {len(files)}"
    total = 0
    for src in files:
        dst = os.path.join(DST_DIR, os.path.basename(src))
        cnt = localize_svg(src, dst)
        total += cnt
        print(f"  {os.path.basename(src)}: {cnt} text nodes localized -> pl/")
    print(f"Localized {len(files)} Kit 03 SVGs ({total} strings total) into {DST_DIR}/")


if __name__ == "__main__":
    main()
