# Wyświetlacz 7-segmentowy, 1 cyfra

## Podstawowe informacje

- Nazwa: jednocyfrowy wyświetlacz 7-segmentowy.
- Model: kostka 10-pinowa. W zestawie częściej wspólna katoda. Wspólną anodę poznajesz po tym, że segment świeci przy LOW, gdy COM jest na 5 V.
- Typ: wyświetlacz.
- Zastosowanie: jedna cyfra, stan, licznik 0–9.
- Zasada działania: siedem kresek i kropka to osobne diody. Wspólna katoda idzie do masy. Każda kreska dostaje własny rezystor. Jeden rezystor na COM sprawia, że cyfra 1 jest jaśniejsza niż 8.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie segmentu | jak dioda czerwona, około 2 V, zawsze przez 220 Ω z 5 V |
| Prąd segmentu | około 10–15 mA przy 220 Ω i 5 V |
| Wspólna elektroda | katoda do GND. Dwa piny COM są ze sobą zwarte |
| Interfejs | 8 pinów GPIO plus masa |

## Budowa i pinout

![Kostka 7-segmentowa, wspólna katoda](../images/7seg-1digit-pinout.svg)

Patrzysz na przód, kropka DP w prawym dolnym rogu. Górny rząd od lewej: g, f, COM, a, b. Dolny rząd od lewej: e, d, COM, c, DP. Numery pinów typowej kostki: a=7, b=6, c=4, d=2, e=1, f=9, g=10, DP=5, COM=3 i 8.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| a | górna kreska, pin 7 | segment, przez 220 Ω |
| b | prawa góra, pin 6 | segment |
| c | prawy dół, pin 4 | segment |
| d | dół, pin 2 | segment |
| e | lewy dół, pin 1 | segment |
| f | lewa góra, pin 9 | segment |
| g | środek, pin 10 | segment |
| DP | kropka, pin 5 | kropka |
| COM | pin 3 i pin 8 | wspólna katoda do GND |

## Zasada działania, krok po kroku

1. COM łączysz z masą.
2. HIGH na pinie segmentu, przez rezystor, zapala kreskę.
3. Cyfra to maska ośmiu bitów. Ósemka pali wszystkie kreski poza kropką.

## Schemat podłączenia

![Uno: D2–D9 przez 220 Ω, COM do GND](../images/7seg-1digit-wiring.svg)

Każdy segment przez własny 220 Ω. COM na GND. Piny D2–D9 jak w lekcji 18.

| Arduino Uno | Wyświetlacz 7-segmentowy, 1 cyfra | Uwagi |
| --- | --- | --- |
| D2 | a | 220 Ω szeregowo |
| D3 | b | 220 Ω |
| D4 | c | 220 Ω |
| D5 | d | 220 Ω |
| D6 | e | 220 Ω |
| D7 | f | 220 Ω |
| D8 | g | 220 Ω |
| D9 | DP | 220 Ω |
| GND | COM | oba piny wspólne |

Okablowanie i schemat ideowy: [lekcja 18](/pl/components/18-seven-segment-displays/).

## Przykładowy kod

Bez biblioteki. Maska jest dla wspólnej katody. Przy wspólnej anodzie odwracasz bity i dajesz COM na 5 V.

```cpp
const uint8_t SEG[8] = {2, 3, 4, 5, 6, 7, 8, 9};
const uint8_t DIGIT[10] = {
  0b00111111, 0b00000110, 0b01011011, 0b01001111, 0b01100110,
  0b01101101, 0b01111101, 0b00000111, 0b01111111, 0b01101111
};

void show(uint8_t mask) {
  for (uint8_t i = 0; i < 8; i++) digitalWrite(SEG[i], (mask >> i) & 1);
}

void setup() {
  for (uint8_t i = 0; i < 8; i++) pinMode(SEG[i], OUTPUT);
  show(DIGIT[3]);
}

void loop() {}
```

Cyfra 3 na wyświetlaczu znaczy, że kolejność a–DP jest dobra. Losowe kreski znaczą przestawione piny. Brak światła przy wspólnym rezystorze na COM to za mały prąd albo zła elektroda wspólna.

## Ograniczenia i problemy

- Jeden rezystor na COM rozjaśnia cyfry z małą liczbą kresek.
- Osiem pinów to dużo GPIO. Do kilku cyfr lepiej wziąć 74HC595 albo TM1637.
- Wspólna anoda z tą maską świeci dopełnienie, nie cyfrę.

## Zastosowania

- Licznik 0–9.
- Jedna cyfra stanu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 18](/pl/components/18-seven-segment-displays/).
