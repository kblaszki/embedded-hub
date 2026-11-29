"""
Polish translations for all 40 IEEE/IEC electrical schematics (30 components + 10 Kit 03).

Technical identifiers, pin names (D9, A0, GND, VCC, SDA, SCL, MOSI, MISO, SCK, CS, TRIG, ECHO,
ENA, ENB, IN1..IN4, Q0..Q7), part numbers (74HC595, L298N, S8050, 1N4007, HC-SR04, SG90, ESP32),
and Arduino API identifiers remain in standard engineering notation.
"""
from __future__ import annotations

PL_TRANSLATIONS: dict[str, str] = {
    # Sheet frame & global labels
    "NOTES": "UWAGI",
    "CIRCUIT EQUATION": "RÓWNANIE OBWODU",
    "5 V Logic": "Logika 5 V",
    "3.3 V ONLY!": "TYLKO 3.3 V!",
    "3.3 V RC522!": "RC522 3.3 V!",
    "3.3 V ESP32!": "ESP32 3.3 V!",
    "Sheet ": "Arkusz ",
    "Common GND": "Wspólna masa (GND)",
    "Pushbutton": "Przycisk",
    "DC Motor": "Silnik DC",
    "Buzzer": "Brzęczyk",

    # 01 - Breadboard, LED & 220 Ohm
    "01 — LED Current-Limiting Circuit": "01 — Obwód LED z rezystorem ograniczającym prąd",
    "5V -> R1 (220 Ohm) -> D1 (5mm LED) -> GND": "5V -> R1 (220 Ω) -> D1 (LED 5 mm) -> GND",
    "LED 5mm (Vf≈2V)": "LED 5 mm (Vf≈2V)",
    "Ohm's Law: I_LED = (5.0V - 2.0V) / 220 Ω = 13.6 mA (safe for LED & Uno).": "Prawo Ohma: I_LED = (5,0V - 2,0V) / 220 Ω = 13,6 mA (bezpieczne dla LED i Uno).",
    "Long leg = Anode (+), flat side / short leg = Cathode (-).": "Dłuższa nóżka = Anoda (+), spłaszczenie / krótsza nóżka = Katoda (-).",
    "Never wire an LED directly across 5V and GND without R1!": "Nigdy nie podłączaj LED bezpośrednio między 5V a GND bez rezystora R1!",

    # 02 - Digital Output Blink
    "02 — Digital Output LED Driver": "02 — Sterowanie LED z wyjścia cyfrowego",
    "Uno D8 (OUTPUT) -> R1 220 Ohm -> D1 -> GND": "Uno D8 (OUTPUT) -> R1 220 Ω -> D1 -> GND",
    "External LED": "Zewnętrzna LED",
    "Onboard L LED": "Wbudowana LED L",
    "HIGH = 5.0V -> current flows D8 -> R1 -> D1 -> GND (LED ON).": "HIGH = 5,0V -> prąd płynie D8 -> R1 -> D1 -> GND (LED ŚWIECI).",
    "LOW  = 0.0V -> 0 mA current (LED OFF). Safe pin limit: <= 20 mA.": "LOW = 0,0V -> prąd 0 mA (LED ZGASZONA). Bezpieczny limit pinu: <= 20 mA.",
    "Use millis() instead of delay() for non-blocking multi-tasking.": "Używaj millis() zamiast delay(), aby nie blokować programu.",

    # 03 - Button + INPUT_PULLUP
    "03 — Pushbutton with Internal Pull-Up": "03 — Przycisk z wewnętrznym podciąganiem (INPUT_PULLUP)",
    "D2 (INPUT_PULLUP) -> SW1 -> GND | D8 -> LED": "D2 (INPUT_PULLUP) -> SW1 -> GND | D8 -> LED",
    "+5V (internal)": "+5V (wewn.)",
    "~35 kΩ (int)": "~35 kΩ (wewn.)",
    "Tactile / Key": "Przycisk / Klucz",
    "Status LED": "LED statusu",
    "Idle (SW1 open): R_PU holds D2 at +5V -> digitalRead(2) == HIGH.": "Spoczynek (SW1 otwarty): R_PU trzyma D2 na +5V -> digitalRead(2) == HIGH.",
    "Pressed (SW1 closed): D2 shorts safely to GND -> digitalRead(2) == LOW.": "Wciśnięty (SW1 zwarty): D2 zwiera bezpiecznie do GND -> digitalRead(2) == LOW.",
    "Always debounce mechanical switch bounce (~25-50 ms) in software.": "Zawsze filtruj drgania styków (debounce ~25-50 ms) w kodzie.",

    # 04 - Power boards & MP1584
    "04 — External Power & MP1584 Buck Topology": "04 — Zasilanie zewnętrzne i przetwornica MP1584",
    "Battery (7-12V) -> MP1584 Buck -> Regulated 5.0V Rail": "Bateria (7-12V) -> MP1584 Buck -> Stabilna szyna 5,0V",
    "BATTERY PACK": "PAKIET BATERII",
    "MP1584EN BUCK": "PRZETWORNICA MP1584",
    "LOAD": "OBC.",
    "UNO / 5V RAIL": "UNO / SZYNA 5V",
    "5V Rail": "Szyna 5V",
    "GND (Shared)": "GND (wspólne)",
    "5.00V (Tune first!)": "5,00V (Ustaw najpierw!)",
    "CRITICAL: Measure MP1584 OUT+ with a multimeter BEFORE connecting Uno/ESP32!": "KRYTYCZNE: Zmierz OUT+ MP1584 multimetrem PRZED podłączeniem Uno/ESP32!",
    "MB102 breadboard-power jumpers select 3.3V or 5V per rail independently.": "Zworki na module MB102 wybierają 3.3V lub 5V osobno dla każdej szyny.",
    "Always tie ALL power grounds together so logic signals share 0V reference.": "Zawsze łącz WSZYSTKIE masy (GND) razem, by sygnały miały wspólne 0V.",

    # 05 - Potentiometer
    "05 — Potentiometer Divider & PWM Dimmer": "05 — Dzielnik potencjometru i ściemniacz PWM",
    "5V -> RV1 10k Pot -> A0 (0-1023) | D9 ~PWM -> LED": "5V -> RV1 10k -> A0 (0-1023) | D9 ~PWM -> LED",
    "10 kΩ Linear": "10 kΩ liniowy",
    "PWM LED": "LED PWM",
    "Wiper voltage: V_A0 = 5.0V * (R_bottom / 10kΩ) -> analogRead(A0) = 0..1023.": "Napięcie ślizgacza: V_A0 = 5,0V * (R_dolne / 10kΩ) -> analogRead(A0) = 0..1023.",
    "Divide by 4 (or map) to feed analogWrite(D9, 0..255) for smooth dimming.": "Podziel przez 4 (lub użyj map()) dla analogWrite(D9, 0..255) — płynna jasność.",

    # 06 - NPN S8050 + DC Motor + Flyback
    "06 — NPN S8050 Low-Side DC Motor Driver": "06 — Tranzystor NPN S8050 i silnik DC z diodą zwrotną",
    "D9 -> R1 1k -> Q1 Base | M1 + Flyback Diode -> +5V": "D9 -> R1 1k -> Baza Q1 | M1 + Dioda zwrotna -> +5V",
    "1 kΩ Base": "1 kΩ (baza)",
    "DC Motor 130": "Silnik DC 130",
    "+5V Ext": "+5V zewn.",
    "Flyback (1N4007)": "Zwrotna (1N4007)",
    "Base current: I_B = (5V - 0.7V) / 1 kΩ = 4.3 mA (safe for Uno D9!).": "Prąd bazy: I_B = (5V - 0,7V) / 1 kΩ = 4,3 mA (bezpieczny dla Uno D9!).",
    "Q1 (S8050) switches up to ~500 mA motor current cleanly to GND.": "Q1 (S8050) bezpiecznie załącza prąd silnika do ~500 mA do masy GND.",
    "Flyback diode D1 absorbs inductive voltage spikes when M1 turns OFF.": "Dioda zwrotna D1 tłumi przepięcia indukcyjne przy wyłączaniu silnika M1.",

    # 07 - XY Joystick
    "07 — 2-Axis XY Joystick Schematic": "07 — Schemat 2-osiowego joysticka XY",
    "Dual 10k Pots (VRx->A0, VRy->A1) + SW (D2)": "Dwa potencjometry 10k (VRx->A0, VRy->A1) + SW (D2)",
    "JOYSTICK XY / PS2": "JOYSTICK XY / PS2",
    "VRx (X-pot)": "VRx (oś X)",
    "VRy (Y-pot)": "VRy (oś Y)",
    "SW (Button)": "SW (Przycisk)",
    "VRx & VRy are two orthogonal 10 kΩ potentiometers centered near ~512.": "VRx i VRy to dwa prostopadłe potencjometry 10 kΩ (środek ok. ~512).",
    "SW shorts to GND when pressed -> enable pinMode(2, INPUT_PULLUP).": "SW zwiera do GND po wciśnięciu -> ustaw pinMode(2, INPUT_PULLUP).",
    "Add a software deadzone (~480..544) around center for clean idle stop.": "Dodaj programową strefę martwą (~480..544) wokół środka dla stabilnego zera.",

    # 08 - Rotary Encoder
    "08 — KY-040 Quadrature Rotary Encoder": "08 — Kwadraturowy enkoder obrotowy KY-040",
    "CLK (D2 INT0) & DT (D3) 90° Phase + SW (D4)": "CLK (D2 INT0) i DT (D3) przesunięte o 90° + SW (D4)",
    "KY-040 ENCODER": "ENKODER KY-040",
    "CLK and DT output 90°-shifted Gray-code pulses (CW vs CCW detection).": "CLK i DT dają impulsy w kodzie Graya przesunięte o 90° (kierunek CW/CCW).",
    "Onboard 10 kΩ pull-ups pull CLK/DT to +5V; SW uses INPUT_PULLUP.": "Wbudowane rezystory 10 kΩ podciągają CLK/DT do +5V; SW wymaga INPUT_PULLUP.",
    "Attach FALLING interrupt on D2 and read D3 to track direction cleanly.": "Podłącz przerwanie FALLING na D2 i czytaj D3, aby precyzyjnie zliczać kroki.",

    # 09 - 4x4 Matrix Keypad
    "09 — 4×4 Matrix Membrane Keypad": "09 — Klawiatura membranowa matrycowa 4×4",
    "4 Row Outputs (D9..D6) × 4 Col Inputs (D5..D2)": "4 wiersze (D9..D6) × 4 kolumny (D5..D2)",
    "4x4 MATRIX KEYPAD": "KLAWIATURA 4x4",
    "R1..R4 (Rows)": "R1..R4 (Wiersze)",
    "C1..C4 (Cols)": "C1..C4 (Kolumny)",
    "16 passive switches arranged in 4 rows × 4 columns (zero VCC/GND needed!).": "16 pasywnych styków w 4 wierszach × 4 kolumnach (nie wymaga VCC ani GND!).",
    "Keypad library drives one Row LOW at a time and scans Columns (INPUT_PULLUP).": "Biblioteka Keypad wystawia LOW kolejno na wiersze i skanuje kolumny (PULLUP).",
    "Pin 1 (leftmost ribbon pin facing front) = Row 1; Pin 8 = Col 4.": "Pin 1 (skrajny lewy od frontu taśmy) = Wiersz 1; Pin 8 = Kolumna 4.",

    # 10 - Motion/Tilt/Vibration/Knock/Impact Switches
    "10 — Tilt, Vibration, Knock & Impact Switches": "10 — Czujniki przechyłu, drgań, wstrząsu i krańcówka",
    "Digital Contact Switch on D2 -> Alert LED D8": "Styk cyfrowy na D2 -> LED alarmowa D8",
    "TILT / VIBR / IMPACT": "PRZECHYŁ / DRGANIA",
    "Uno D8 ->": "Uno D8 ->",
    "Trigger LED": "LED alarmowa",
    "Passive spring/ball switches close momentarily (<10 ms) on tilt or impact.": "Pasywne styki kulkowe/sprężynowe zwierają na chwilę (<10 ms) przy wstrząsie.",
    "Keep loop() non-blocking (no long delay()) so brief knock pulses aren't missed.": "Nie blokuj pętli loop() długim delay(), aby nie przegapić krótkich impulsów.",
    "impact-sensor micro-switch has COM/NO contacts pre-pulled on its 3-pin PCB.": "Krańcówka impact-sensor ma wyprowadzone styki COM/NO z rezystorem na płytce.",

    # 11 - Magnetic Hall & Reed
    "11 — Magnetic Reed & Hall Effect Sensors": "11 — Czujniki magnetyczne: kontaktron i efekt Halla",
    "Digital DO (D2) + Linear Analog AO (A0)": "Wyjście cyfrowe DO (D2) + liniowe analogowe AO (A0)",
    "HALL / REED MODULE": "MODUŁ HALL / REED",
    "AO (Linear)": "AO (Liniowe)",
    "Reed switches close mechanically in any magnetic pole; Hall detects South/North.": "Kontaktron zwiera przy obu biegunach; czujnik Halla rozróżnia biegun N i S.",
    "Linear Hall (KY-024): idle AO ≈ 512 (~2.5V), rises/drops with magnet pole.": "Liniowy Hall (KY-024): w spoczynku AO ≈ 512 (~2,5V), rośnie/spada od bieguna.",
    "Tune the blue LM393 trimpot to adjust the digital DO switching distance.": "Niebieski potencjometr LM393 ustawia próg zadziałania wyjścia cyfrowego DO.",

    # 12 - Touch & Optical IR
    "12 — Metal Touch & Optical IR Sensors": "12 — Czujniki dotyku i optyczne czujniki IR",
    "TCRT5000 / FC-51 / KY-010 / KY-036 -> D2 & A0": "TCRT5000 / FC-51 / KY-010 / KY-036 -> D2 i A0",
    "OPTICAL / TOUCH": "OPTYCZNY / DOTYK",
    "AO (Opt)": "AO (Opcj.)",
    "FC-51 obstacle-ir: DO goes LOW when IR reflects off an object (2-30 cm).": "FC-51 (przeszkody): DO przechodzi w LOW po odbiciu IR od obiektu (2-30 cm).",
    "TCRT5000 line-tracker: white reflects IR (LOW), black tape absorbs IR (HIGH).": "TCRT5000 (linia): jasne tło odbija IR (LOW), czarna taśma pochłania IR (HIGH).",
    "KY-010 optical-break: slot clear -> LOW, slot blocked by encoder disc -> HIGH.": "KY-010 (szczelinowy): szczelina pusta -> LOW, zasłonięta tarczą -> HIGH.",

    # 13 - RGB & Dual-Color LEDs
    "13 — RGB Common-Cathode PWM Driver": "13 — Sterownik PWM diody RGB (wspólna katoda)",
    "D9/D10/D11 -> 3x Separate 220 Ohm -> RGB -> GND": "D9/D10/D11 -> 3x osobne 220 Ω -> RGB -> GND",
    "Common Cathode (-)": "Wspólna katoda (-)",
    "D_Red (Red)": "D_R (Czerw.)",
    "D_Grn (Grn)": "D_G (Ziel.)",
    "D_Blu (Blu)": "D_B (Nieb.)",
    "ALWAYS use 3 separate 220 Ω resistors (Vf_Red≈2.0V vs Vf_Blue/Green≈3.1V)!": "ZAWSZE używaj 3 osobnych rezystorów 220 Ω (Vf_R≈2,0V vs Vf_G/B≈3,1V)!",
    "Common Cathode: common leg -> GND, analogWrite(255) = full bright.": "Wspólna katoda: wspólna nóżka -> GND, analogWrite(255) = pełna jasność.",
    "Common Anode PCB: common -> +5V, invert PWM: analogWrite(255 - val).": "Wspólna anoda: wspólny pin -> +5V, odwróć PWM: analogWrite(255 - val).",

    # 14 - Buzzers
    "14 — Active / Passive Buzzer & Trigger Button": "14 — Brzęczyk aktywny / pasywny i przycisk wyzwalający",
    "D8 -> BZ1 (DC or tone()) | D2 (PULLUP) -> SW1 -> GND": "D8 -> BZ1 (DC lub tone()) | D2 (PULLUP) -> SW1 -> GND",
    "Active / Passive": "Aktywny / Pasywny",
    "Play Trigger": "Przycisk dźwięku",
    "Active buzzer: built-in oscillator -> digitalWrite(D8, HIGH) beeps ~2.3 kHz.": "Brzęczyk aktywny: wbudowany generator -> digitalWrite(D8, HIGH) piszczy ~2,3 kHz.",
    "Passive buzzer: needs square wave -> tone(D8, freqHz, ms) (uses Timer2).": "Brzęczyk pasywny: wymaga fali prostokątnej -> tone(D8, Hz, ms) (używa Timer2).",
    "Note: tone() disables PWM on Uno pins D3 and D11 while sounding.": "Uwaga: funkcja tone() wyłącza PWM na pinach Uno D3 i D11 podczas grania.",

    # 15 - Relay
    "15 — 1-Channel Opto-Isolated Relay Circuit": "15 — Przekaźnik 1-kanałowy z optoizolacją",
    "D7 (Active-LOW) -> Coil | Isolated COM-NO 5V LED Load": "D7 (Active-LOW) -> Cewka | Odizolowany obwód COM-NO 5V",
    "5V RELAY MODULE": "PRZEKAŹNIK 5V",
    "IN (Active-LOW)": "IN (Aktywny LOW)",
    "NO (Norm Open)": "NO (Normal. otw.)",
    "NC (Norm Closed)": "NC (Normal. zam.)",
    "+5V Safe Load": "+5V bezpieczne",
    "Demo Load": "Obciążenie 5V",
    "Load GND": "GND obciążenia",
    "Set digitalWrite(D7, HIGH) BEFORE pinMode(D7, OUTPUT) to prevent boot click!": "Ustaw digitalWrite(D7, HIGH) PRZED pinMode(D7, OUTPUT), by uniknąć kliknięcia!",
    "COM-NO is a dry isolated switch (~10 ms switch time) — NEVER use analogWrite()!": "COM-NO to izolowany styk (~10 ms) — NIGDY nie steruj cewką przez analogWrite()!",
    "SAFETY: Practice ONLY with safe 5-12V DC loads — NEVER open 230V AC mains!": "BEZPIECZEŃSTWO: Testuj TYLKO na bezpiecznym 5-12V DC — NIGDY na sieci 230V!",

    # 16 - 74HC595
    "16 — 74HC595 8-Bit Shift Register (DIP-16)": "16 — 8-bitowy rejestr przesuwny 74HC595 (DIP-16)",
    "3 Uno Pins (DS/SHCP/STCP) -> 8x LEDs via 220 Ohm": "3 piny Uno (DS/SHCP/STCP) -> 8x LED przez 220 Ω",
    "D11 (Data)": "D11 (Dane)",
    "D12 (Clock)": "D12 (Zegar)",
    "D8 (Latch)": "D8 (Zatrzask)",
    "9:Q7' (Chain)": "9:Q7' (Kaskada)",
    "Next 74HC595 DS": "Kolejny 74HC595 DS",
    "LED0 (5mm)": "LED0 (5 mm)",
    "LED1 (5mm)": "LED1 (5 mm)",
    "LED2 (5mm)": "LED2 (5 mm)",
    "MANDATORY TIES: Pin 10 (MR/SRCLR) -> +5V, Pin 13 (OE) -> GND!": "OBOWIĄZKOWO: Pin 10 (MR/SRCLR) -> +5V, Pin 13 (OE) -> GND!",
    "Keep total IC VCC/GND current <= 70 mA (~8 mA/LED with 220-330 Ω).": "Utrzymuj łączny prąd układu <= 70 mA (~8 mA/LED z rezystorami 220-330 Ω).",
    "Sequence: STCP LOW -> shiftOut(D11, D12, MSBFIRST, byte) -> STCP HIGH.": "Sekwencja: STCP LOW -> shiftOut(D11, D12, MSBFIRST, bajt) -> STCP HIGH.",

    # 17 - Laser & IR Remote
    "17 — 38 kHz IR Receiver & 650 nm Laser Module": "17 — Odbiornik IR 38 kHz i moduł lasera 650 nm",
    "VS1838B RX (D2) + Laser (D9) + Opt IR TX (D3)": "VS1838B RX (D2) + Laser (D9) + opcj. IR TX (D3)",
    "IR TX S (Opt)": "IR TX S (Opcj.)",
    "VS1838B demodulates 38 kHz NEC packets from ir-remote (use IRremote v4+).": "VS1838B demoduluje ramki NEC 38 kHz z pilota ir-remote (biblioteka IRremote v4+).",
    "Always verify silkscreen pin order on ir-receiver before powering 5V!": "Zawsze sprawdź kolejność pinów na płytce ir-receiver przed podaniem 5V!",
    "EYE SAFETY: Never look into 650 nm laser-module or aim at eyes/mirrors.": "OCHRONA OCZU: Nigdy nie patrz w wiązkę lasera 650 nm ani nie celuj w oczy/lustra.",

    # 18 - 7-Segment Displays
    "18 — 1-Digit 7-Segment Display (Common Cathode)": "18 — Wyświetlacz 7-segmentowy 1-cyfrowy (wsp. katoda)",
    "D2..D9 -> 8x 220 Ohm -> Segments a..g, DP -> COM GND": "D2..D9 -> 8x 220 Ω -> Segmenty a..g, DP -> COM GND",
    "D9 (DP dot)": "D9 (kropka DP)",
    "a..g (7 segs)": "a..g (7 segm.)",
    "COM (Pins 3,8)": "COM (Piny 3,8)",
    "Every segment (a..g, DP) MUST have its own 220 Ω resistor for uniform brightness.": "Każdy segment (a..g, DP) MUSI mieć własny rezystor 220 Ω dla równej jasności.",
    "Common Cathode: COM -> GND, HIGH lights segment (Common Anode: COM -> 5V).": "Wspólna katoda: COM -> GND, HIGH zapala segment (Wsp. anoda: COM -> 5V).",
    "4-digit bare displays multiplex DIG1..DIG4 (D10..D13); TM1637 uses CLK/DIO.": "Wyświetlacz 4-cyfrowy multipleksuje DIG1..DIG4 (D10..D13); TM1637 używa CLK/DIO.",

    # 19 - 8x8 Matrix MAX7219
    "19 — MAX7219 8×8 LED Matrix (3-Wire SPI)": "19 — Matryca LED 8×8 MAX7219 (3-przewodowe SPI)",
    "D11 DIN, D10 CS, D13 CLK -> 64 Multiplexed LEDs": "D11 DIN, D10 CS, D13 CLK -> 64 multipleksowane LED",
    "DIN (Input!)": "DIN (Wejście!)",
    "ALWAYS wire Arduino to the INPUT side (DIN), NEVER the daisy-chain DOUT side!": "ZAWSZE podłączaj Arduino do strony WEJŚCIOWEJ (DIN), NIGDY do wyjścia DOUT!",
    "Call lc.shutdown(0, false) at boot and keep setIntensity(0, 2..4) on USB 5V.": "Wywołaj lc.shutdown(0, false) na starcie i trzymaj setIntensity(0, 2..4) na USB.",
    "Daisy-chain DOUT -> next DIN to drive multiple panels from the same 3 pins.": "Łącz kaskadowo DOUT -> kolejne DIN, aby sterować wieloma matrycami z 3 pinów.",

    # 20 - I2C LCD 1602 & OLED
    "20 — Shared I2C Bus: LCD 1602 & OLED 128×32": "20 — Wspólna magistrala I2C: LCD 1602 i OLED 128×32",
    "A4 (SDA) & A5 (SCL) with 4.7k Pull-Ups -> 0x27 & 0x3C": "A4 (SDA) i A5 (SCL) z podciąganiem 4,7k -> 0x27 i 0x3C",
    "Open-drain I2C bus allows multiple devices on A4/A5 with unique 7-bit hex IDs.": "Magistrala I2C (open-drain) obsługuje wiele modułów na A4/A5 po unikalnych adresach.",
    "LCD1602 blank/blocks -> adjust blue contrast trimpot on PCF8574 backpack!": "Pusty LCD1602 lub prostokąty -> wyreguluj niebieski potencjometr kontrastu z tyłu!",
    "Run the I2C scanner in Lesson 20 to verify 0x27 vs 0x3F (LCD) and 0x3C (OLED).": "Uruchom skaner I2C z Lekcji 20, by sprawdzić adres 0x27/0x3F (LCD) i 0x3C (OLED).",

    # 21 - LDR + Flame + Sound
    "21 — LDR Voltage Divider & LM393 Threshold": "21 — Dzielnik fotorezystora LDR i próg LM393",
    "5V -> LDR1 -> A0 -> R1 10k -> GND | D8 LED + D2 DO": "5V -> LDR1 -> A0 -> R1 10k -> GND | D8 LED + D2 DO",
    "Photoresistor": "Fotorezystor",
    "10 kΩ Pull-down": "10 kΩ (do masy)",
    "LM393 DO (Sound/Flame)": "LM393 DO (Dźwięk/Ogień)",
    "Alert LED": "LED alarmowa",
    "Divider formula: V_A0 = 5V * (10 kΩ / (R_LDR + 10 kΩ)) -> bright = high A0.": "Wzór dzielnika: V_A0 = 5V * (10 kΩ / (R_LDR + 10 kΩ)) -> jasno = wyższe A0.",
    "For flame/sound boards, wire VCC/GND + AO->A0 + DO->D2 (tune blue trimpot).": "Dla modułów płomienia/dźwięku: VCC/GND + AO->A0 + DO->D2 (ustaw potencjometr).",
    "Poll sound-microphone without delay() so 5-20 ms clap spikes are caught!": "Odczytuj sound-microphone bez delay(), by wyłapać krótkie impulsy (5-20 ms)!",

    # 22 - Temp & Humidity
    "22 — Thermal Sensors: LM35, DS18B20 & DHT": "22 — Czujniki temperatury i wilgotności: LM35, DS18B20, DHT",
    "LM35 (A0) | DS18B20 1-Wire (D4 + 4.7k Pull-Up) | DHT (D2)": "LM35 (A0) | DS18B20 1-Wire (D4 + 4,7k Pull-Up) | DHT (D2)",
    "Bare DS18B20 REQUIRES R_PU = 4.7 kΩ between DQ (D4) and +5V (open-drain bus).": "Goły DS18B20 WYMAGA rezystora R_PU = 4,7 kΩ między DQ (D4) a +5V (open-drain).",
    "LM35 flat face toward you: Left=+5V, Middle=A0, Right=GND (never reverse!).": "LM35 płaską stroną do siebie: Lewy=+5V, Środek=A0, Prawy=GND (nie odwracaj!).",
    "DHT11/22 minimum polling interval is 2 seconds (faster calls return NaN).": "Minimalny odstęp odczytów DHT11/22 to 2 sekundy (częstsze zwracają NaN).",

    # 23 - Water/Soil & PIR
    "23 — Power-Gated Water/Soil Probe & PIR Motion": "23 — Sonda wody/gleby (zasilana impulsowo) i PIR",
    "D7 Powers Probe Only 10ms/Read | PIR OUT -> D2": "D7 zasila sondę tylko 10 ms/odczyt | PIR OUT -> D2",
    "PROBE + HC-SR501": "SONDA + HC-SR501",
    "D7 (PWR GATE)": "D7 (ZASIL. SONDY)",
    "Probe VCC": "Sonda VCC",
    "Probe AO": "Sonda AO",
    "5V (Always ON)": "5V (Stałe)",
    "All GND": "Wspólne GND",
    "ANTI-CORROSION: D7 energizes resistive water/soil probe ONLY 10 ms per read!": "ANTYKOROZJA: D7 zasila sondę oporową TYLKO przez 10 ms w trakcie pomiaru!",
    "HC-SR501 PIR requires 30-60 s warm-up after power-on; OUT is 3.3V HIGH.": "Czujnik PIR HC-SR501 potrzebuje 30-60 s rozgrzania; wyjście OUT daje 3,3V HIGH.",
    "Keep top SMD components of water-sensor completely dry!": "Górna część modułu water-sensor z elektroniką SMD musi pozostać całkowicie sucha!",

    # 24 - HC-SR04 & Pulse
    "24 — HC-SR04 Sonar & Optical PPG Pulse Sensor": "24 — Sonar HC-SR04 i optyczny czujnik pulsu PPG",
    "D10 TRIG (10us), D11 ECHO (Timeout 30ms) + A0 PPG": "D10 TRIG (10 us), D11 ECHO (Timeout 30 ms) + A0 PPG",
    "HC-SR04 + PULSE": "HC-SR04 + PULS",
    "VCC (Both)": "VCC (Oba)",
    "Pulse PPG S": "Puls PPG S",
    "GND (Both)": "GND (Oba)",
    "Distance formula: cm = pulseIn(D11, HIGH, 30000UL) / 58.2 (wait >= 60 ms).": "Wzór odległości: cm = pulseIn(D11, HIGH, 30000UL) / 58,2 (odstęp >= 60 ms).",
    "ECHO outputs 5V! Use a 1kΩ/2kΩ divider if wiring HC-SR04 to 3.3V ESP32.": "ECHO podaje 5V! Zastosuj dzielnik 1kΩ/2kΩ przy podłączaniu HC-SR04 do ESP32 3,3V.",
    "Rest fingertip lightly on pulse-sensor and open Serial Plotter for PPG wave.": "Przyłóż lekko opuszki palca do pulse-sensor i otwórz Kreślarkę (Serial Plotter).",

    # 25 - RTC
    "25 — Real-Time Clock Module (DS1302 / DS3231)": "25 — Zegar czasu rzeczywistego RTC (DS1302 / DS3231)",
    "DS1302 3-Wire (D6/D7/D5) or DS3231 I2C (A4/A5)": "DS1302 3-przew. (D6/D7/D5) lub DS3231 I2C (A4/A5)",
    "Inspect chip silkscreen: DS1302 uses 3 pins (CLK/DAT/RST); DS3231 uses I2C 0x68.": "Sprawdź napis na układzie: DS1302 ma 3 piny (CLK/DAT/RST); DS3231 używa I2C 0x68.",
    "Insert CR2032 coin battery with '+' side UP to keep time during power loss.": "Włóż baterię CR2032 stroną '+' DO GÓRY, aby zegar pamiętał czas bez zasilania.",
    "Only write compile time once (guard with IsDateTimeValid() check).": "Zapisuj czas kompilacji tylko raz (zabezpiecz warunkiem IsDateTimeValid()).",

    # 26 - MPU6050
    "26 — 6-Axis IMU: MPU6050 (GY-521 I2C 0x68)": "26 — 6-osiowe IMU: MPU6050 (GY-521 I2C 0x68)",
    "A4 SDA / A5 SCL | AD0->GND (0x68) | D8 Tilt LED": "A4 SDA / A5 SCL | AD0->GND (0x68) | D8 LED przechyłu",
    "VCC (Onboard LDO)": "VCC (LDO na płytce)",
    "Wake MPU6050 in setup(): write 0x00 to register PWR_MGMT_1 (0x6B)!": "Wybudź MPU6050 w setup(): zapisz 0x00 do rejestru PWR_MGMT_1 (0x6B)!",
    "Verify onboard 3.3V LDO regulator on GY-521 before wiring VCC to 5V.": "Sprawdź obecność stabilizatora 3,3V LDO na GY-521 przed podłączeniem VCC do 5V.",
    "Shares A4/A5 cleanly with LCD1602 (0x27) and OLED (0x3C) — zero conflict.": "Współdzieli A4/A5 z LCD1602 (0x27) i OLED (0x3C) — zero konfliktów adresów.",

    # 27 - RFID RC522 & SD
    "27 — Shared SPI Bus: RFID RC522 (3.3V!) & SD": "27 — Wspólna magistrala SPI: RFID RC522 (3.3V!) i SD",
    "Shared SCK/MOSI/MISO + Separate CS (D10 & D4)": "Wspólne SCK/MOSI/MISO + osobne CS (D10 i D4)",
    "SD CARD (SPI)": "KARTA SD (SPI)",
    "+3.3V ONLY!": "TYLKO +3.3V!",
    "3.3V ONLY": "TYLKO 3.3V",
    "Shared D13/11/12": "Wspólne D13/11/12",
    "CRITICAL: NEVER connect rfid-rc522 VCC to 5V — 5V destroys MFRC522 instantly!": "KRYTYCZNE: NIGDY nie podłączaj VCC rfid-rc522 do 5V — 5V niszczy MFRC522!",
    "RC522 pin printed 'SDA' is SPI Chip Select (D10), NOT I2C A4.": "Pin opisany 'SDA' na RC522 to SPI Chip Select (D10), a NIE szyna I2C A4!",
    "Keep only ONE SPI device's CS LOW at a time (D10 for RC522, D4 for SD).": "Tylko JEDNO urządzenie SPI może mieć stan LOW na CS naraz (D10 lub D4).",

    # 28 - Servo & Stepper
    "28 — SG90 Servo & 28BYJ-48 Stepper (ULN2003)": "28 — Serwo SG90 i silnik krokowy 28BYJ-48 (ULN2003)",
    "D9 Servo (Timer1) + D4..D7 ULN2003 + External 5V Rail": "D9 Serwo (Timer1) + D4..D7 ULN2003 + Zewn. szyna 5V",
    "SG90 MICRO SERVO": "MIKROSERWO SG90",
    "ULN2003 DRIVER": "STEROWNIK ULN2003",
    "D9 (Servo PWM)": "D9 (PWM serwa)",
    "Orange (SIG)": "Pomarańcz. (SIG)",
    "Red (+5V Ext)": "Czerw. (+5V zewn.)",
    "Brown (GND)": "Brązowy (GND)",
    "+5V Ext": "+5V zewn.",
    "5-Pin JST": "Wtyk JST 5-pin",
    "4-Wire Bus": "Szyna 4-przew.",
    "Stepper constructor MUST swap middle pins: Stepper(2048, 4, 6, 5, 7)!": "Konstruktor Stepper WYMAGA zamiany środkowych pinów: Stepper(2048, 4, 6, 5, 7)!",
    "Servo.h hijacks Timer1 on Uno -> disables analogWrite() on D9 and D10.": "Biblioteka Servo.h przejmuje Timer1 na Uno -> wyłącza analogWrite() na D9 i D10.",
    "Use external 5V + Common GND so servo/stepper peaks never brown out Uno.": "Użyj zewnętrznego 5V + wspólnego GND, by skoki prądu nie resetowały Uno.",

    # 29 - L298N + TT Motors
    "29 — L298N Dual H-Bridge & TT Gear Motors": "29 — Podwójny mostek H L298N i silniki z przekładnią TT",
    "Kit 03 Pin Map: ENA=D5, ENB=D6, IN1..4=D4/7/8/12": "Mapa pinów Kit 03: ENA=D5, ENB=D6, IN1..4=D4/7/8/12",
    "L298N H-BRIDGE": "MOSTEK H L298N",
    "ENA (no jumper)": "ENA (bez zworki)",
    "ENB (no jumper)": "ENB (bez zworki)",
    "+6..9V Bat": "+6..9V Bat.",
    "Left TT (×2)": "Lewe TT (×2)",
    "Right TT (×2)": "Prawe TT (×2)",
    "Remove plastic jumpers on ENA & ENB before wiring D5 & D6 PWM!": "Zdejmij plastikowe zworki z ENA i ENB przed podłączeniem PWM z D5 i D6!",
    "L298N drops ~2V internally -> start PWM >= 130 so TT motors overcome friction.": "L298N traci ~2V wewnętrznie -> zacznij od PWM >= 130, by pokonać opory przekładni.",
    "Always tie Battery (-), L298N GND, and Arduino Uno GND together.": "Zawsze łącz razem: Bateria (-), L298N GND oraz Arduino Uno GND.",

    # 30 - ESP32 DevKit
    "30 — ESP32 DevKit (3.3V Logic & 5V Divider)": "30 — ESP32 DevKit (Logika 3.3V i dzielnik 5V->3.3V)",
    "GPIO23 -> 220R -> Blue LED | 5V Sensor -> 1k/2k -> GPIO": "GPIO23 -> 220 Ω -> Niebieska LED | Czujnik 5V -> 1k/2k",
    "5V Sensor Out": "Wyjście czujnika 5V",
    "3.33V Safe!": "Bezpieczne 3,33V!",
    "Blue LED (~5mA)": "Nieb. LED (~5 mA)",
    "+3.3V Logic Rail": "Szyna logiki +3.3V",
    "STRICT 3.3V RULE: ESP32 GPIOs are NOT 5V tolerant -> always use R2/R3 divider!": "ZASADA 3,3V: Piny ESP32 NIE tolerują 5V -> zawsze stosuj dzielnik R2/R3!",
    "When Wi-Fi is active, ADC2 is locked -> use ADC1 (GPIO32..39) for analogRead().": "Gdy Wi-Fi działa, ADC2 jest zajęty -> używaj ADC1 (GPIO32..39) dla analogRead().",
    "Avoid pulling strapping pins (GPIO0, 2, 12, 15) externally during boot.": "Nie wymuszaj stanów na pinach startowych (GPIO0, 2, 12, 15) podczas rozruchu.",

    # Kit 03 / 00 - Power
    "Kit 03 / 00 — Power Architecture": "Kit 03 / 00 — Architektura zasilania",
    "4xAA (6V) -> L298N VMS | USB/Reg 5V -> Uno + Shield": "4xAA (6V) -> L298N VMS | USB/5V -> Uno + Shield V5",
    "4xAA BATTERY": "KOSZYK 4xAA",
    "+6V (Motor)": "+6V (Silniki)",
    "L298N DRIVER": "STEROWNIK L298N",
    "4x TT Motors": "4x Silniki TT",
    "Separate motor battery (6-9V) from Uno logic so motor spikes don't reset Uno.": "Oddziel baterię silników (6-9V) od logiki Uno, by skoki prądu nie resetowały MCU.",
    "On Sensor Shield V5, remove SEL jumper whenever external 5V feeds the screw block!": "Na Sensor Shield V5 zdejmij zworkę SEL, gdy podajesz zewnętrzne 5V na terminal!",
    "Unify ALL grounds (Battery -, L298N GND, Uno GND) at a single star point.": "Połącz WSZYSTKIE masy (Bateria -, L298N GND, Uno GND) w jeden wspólny punkt.",

    # Kit 03 / 01 - 4WD Parallel Motors
    "Kit 03 / 01 — 4WD Motor Parallel Pairing": "Kit 03 / 01 — Równoległe parowanie silników 4WD",
    "Left Front+Rear -> OUT1/2 | Right Front+Rear -> OUT3/4": "Lewy Przód+Tył -> OUT1/2 | Prawy Przód+Tył -> OUT3/4",
    "L298N OUTPUTS": "WYJŚCIA L298N",
    "Front-Left": "Lewy przód",
    "Rear-Left": "Lewy tył",
    "Front-Right": "Prawy przód",
    "Rear-Right": "Prawy tył",
    "Wire both Left TT motors in parallel to OUT1/OUT2 (same spin direction!).": "Połącz oba lewe silniki TT równolegle do OUT1/OUT2 (ten sam kierunek obrotów!).",
    "Wire both Right TT motors in parallel to OUT3/OUT4 (reverse pair if opposite).": "Połącz oba prawe silniki TT równolegle do OUT3/OUT4 (zamień kable, jeśli kręci odwrotnie).",
    "Mount 20-slot encoder discs on rear inner shafts before tightening brackets.": "Załóż 20-szczelinowe tarcze enkodera na tylne osie przed dokręceniem uchwytów.",

    # Kit 03 / 02 - L298N Pin Map
    "Kit 03 / 02 — L298N H-Bridge Pin Map": "Kit 03 / 02 — Mapa połączeń mostka H L298N",
    "GND + Bat(-)": "GND + Bat(-)",
    "D9 & D10 are deliberately left free for Servo.h (Timer1) and HC-SR04!": "Piny D9 i D10 są celowo wolne dla Servo.h (Timer1) oraz czujnika HC-SR04!",
    "Pull ENA & ENB jumpers off so D5 & D6 modulate motor speed (0..255).": "Zdejmij zworki ENA i ENB, aby D5 i D6 regulowały prędkość silników (0..255).",

    # Kit 03 / 03 - Sensor Shield V5
    "Kit 03 / 03 — Sensor Shield V5 Distribution": "Kit 03 / 03 — Dystrybucja sygnałów na Sensor Shield V5",
    "Clean S/V/G 3-Pin Rails for Motors, Servo & Sensors": "Wygodne 3-pinowe szyny S/V/G dla silników, serwa i czujników",
    "L298N Control": "Sterowanie L298N",
    "SG90 Servo": "Serwo SG90",
    "3x IR Trackers": "3x Czujniki linii IR",
    "Power Rails (SEL!)": "Szyny zasilania (SEL!)",
    "Every digital & analog header provides dedicated Signal (S), +5V (V), GND (G).": "Każdy pin cyfrowy i analogowy ma własną kolumnę: Sygnał (S), +5V (V), GND (G).",
    "REMOVE the 'SEL' jumper when supplying external 5V to the blue power terminal!": "ZDEJMIJ zworkę 'SEL', gdy zasilasz niebieskie złącze śrubowe z zewnętrznego 5V!",

    # Kit 03 / 04 - Differential Drive & PWM
    "Kit 03 / 04 — Differential Drive & PWM Trim": "Kit 03 / 04 — Napęd różnicowy i regulacja PWM",
    "Left Channel (D5/D4/D7) & Right Channel (D6/D8/D12)": "Kanał lewy (D5/D4/D7) i kanał prawy (D6/D8/D12)",
    "L298N (DIFF DRIVE)": "L298N (NAPĘD RÓŻN.)",
    "ENA (Left Speed)": "ENA (Prędkość L)",
    "IN1/IN2 (Left Dir)": "IN1/IN2 (Kierunek L)",
    "ENB (Right Speed)": "ENB (Prędkość P)",
    "IN3/IN4 (Right Dir)": "IN3/IN4 (Kierunek P)",
    "Differential steering: Left > Right turns right; Left = -Right pivots in place.": "Sterowanie różnicowe: Lewa > Prawa skręca w prawo; Lewa = -Prawa obraca w miejscu.",
    "Apply LEFT_TRIM / RIGHT_TRIM scale factors if one gearbox runs faster.": "Użyj współczynników LEFT_TRIM / RIGHT_TRIM, gdy jedna przekładnia jest szybsza.",

    # Kit 03 / 05 - Ultrasonic HC-SR04
    "Kit 03 / 05 — HC-SR04 Ultrasonic Sensor": "Kit 03 / 05 — Czujnik ultradźwiękowy HC-SR04",
    "TRIG=D10 (10us), ECHO=D11 (Timeout 30ms), 5V & GND": "TRIG=D10 (10 us), ECHO=D11 (Timeout 30 ms), 5V i GND",
    "Wait >= 60 ms between pings; always pass 30000UL timeout to pulseIn().": "Odczekaj >= 60 ms między pomiarami; zawsze podawaj timeout 30000UL w pulseIn().",
    "Median-of-3 filtering rejects random floor/table reflections cleanly.": "Filtr medianowy z 3 pomiarów skutecznie odrzuca przypadkowe fałszywe echa.",

    # Kit 03 / 06 - Servo SG90 + Pan Turret
    "Kit 03 / 06 — SG90 Pan Turret + HC-SR04": "Kit 03 / 06 — Głowica obrotowa SG90 + HC-SR04",
    "Servo on D9 (Timer1) + Sonar on D10/D11 (No Conflict!)": "Serwo na D9 (Timer1) + Sonar D10/D11 (Bez konfliktu!)",
    "TURRET": "GŁOWICA",
    "SG90 Orange SIG": "SG90 Pomarańcz. SIG",
    "Servo + Sonar VCC": "Serwo + Sonar VCC",
    "5V Rail": "Szyna 5V",
    "Because L298N PWM uses D5/D6 (Timer0), Servo.h on D9 (Timer1) causes ZERO conflict!": "Ponieważ PWM L298N używa D5/D6 (Timer0), Servo.h na D9 (Timer1) nie koliduje!",
    "Clamp sweep inside 25°..155° and pause ~250 ms after each move before pinging.": "Ogranicz obrót do 25°..155° i odczekaj ~250 ms po ruchu przed pomiarem echa.",

    # Kit 03 / 07 - Autonomous Obstacle Avoidance
    "Kit 03 / 07 — Full Obstacle Avoidance Loop": "Kit 03 / 07 — Pełna pętla omijania przeszkód",
    "HC-SR04 + SG90 Turret + L298N 4WD State Machine": "HC-SR04 + Głowica SG90 + Maszyna stanów 4WD L298N",
    "SUBSYSTEM BUS": "MAGISTRALA PODZESP.",
    "L298N Drive": "Napęd L298N",
    "SG90 Turret": "Głowica SG90",
    "HC-SR04 Sonar": "Sonar HC-SR04",
    "5V / 6V Bat": "5V / 6V Bat.",
    "Dual Power + GND": "Podwójne zasil. + GND",
    "State machine: CRUISE -> STOP (<28 cm) -> SCAN LEFT/RIGHT -> TURN -> CRUISE.": "Maszyna stanów: JAZDA -> STOP (<28 cm) -> SKAN L/P -> SKRĘT -> JAZDA.",
    "Always lift wheels on a test block before uploading new autonomy code!": "Zawsze podnieś koła na podstawce przed wgraniem nowego kodu autonomii!",

    # Kit 03 / 08 - 3-Channel IR Line Following
    "Kit 03 / 08 — 3-Channel IR Line Tracker Array": "Kit 03 / 08 — 3-kanałowa listwa czujników linii IR",
    "Left=A0, Center=A1, Right=A2 (TCRT5000) -> Uno + L298N": "Lewy=A0, Środek=A1, Prawy=A2 (TCRT5000) -> Uno + L298N",
    "A0 (IR Left)": "A0 (IR Lewy)",
    "A1 (IR Center)": "A1 (IR Środek)",
    "A2 (IR Right)": "A2 (IR Prawy)",
    "LEFT TCRT5000": "LEWY TCRT5000",
    "CENTER TCRT5000": "ŚRODKOWY TCRT5000",
    "RIGHT TCRT5000": "PRAWY TCRT5000",
    "+5V / GND Bus": "Szyna +5V / GND",
    "To L298N Drive": "Do napędu L298N",
    "Mount IR emitters ~10-15 mm above the floor; tune each blue trimpot over black tape.": "Zamontuj czujniki IR ~10-15 mm nad podłożem; wyreguluj potencjometry nad taśmą.",
    "Digital pattern (L,C,R): 010=Straight, 100=Steer Left, 001=Steer Right, 000=Search.": "Wzorzec (L,Ś,P): 010=Prosto, 100=W lewo, 001=W prawo, 000=Szukaj linii.",
    "All 3 IR sensors use A0/A1/A2 — zero overlap with L298N, Servo, or HC-SR04!": "Wszystkie 3 czujniki IR używają A0/A1/A2 — zero kolizji z L298N, Serwem i HC-SR04!",

    # Kit 03 / 09 - ESP32 Upgrade
    "Kit 03 / 09 — ESP32 Wi-Fi + MP1584 Upgrade": "Kit 03 / 09 — Rozbudowa o ESP32 Wi-Fi i MP1584",
    "2S Li-ion -> MP1584 (5V) -> ESP32 + 1k/2k ECHO Divider": "2S Li-ion -> MP1584 (5V) -> ESP32 + dzielnik ECHO 1k/2k",
    "IN1..IN4 (Dir)": "IN1..IN4 (Kier.)",
    "CRITICAL: Step 5V HC-SR04 ECHO down via R1=1kΩ / R2=2kΩ to 3.33V for ESP32!": "KRYTYCZNE: Obniż 5V z ECHO HC-SR04 dzielnikiem R1=1kΩ / R2=2kΩ do 3,33V!",
    "L298N accepts 3.3V logic HIGH cleanly (~2.3V threshold); power ESP32 via MP1584 5V.": "L298N poprawnie czyta logikę 3,3V (próg ~2,3V); zasilaj ESP32 przez MP1584 5V.",
    "OLED 128x32 (0x3C) and MPU6050 (0x68) share GPIO21/22 natively at 3.3V.": "OLED 128x32 (0x3C) i MPU6050 (0x68) współdzielą GPIO21/22 natywnie przy 3,3V.",
}
