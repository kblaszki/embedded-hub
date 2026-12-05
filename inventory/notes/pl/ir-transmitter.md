# Nadajnik IR

## Podstawowe informacje

- Nazwa: dioda nadawcza podczerwieni.
- Model: dioda około 940 nm, goła albo na małej płytce.
- Typ: aktuator.
- Zastosowanie: własny pilot, bariera z `ir-receiver` po drugiej stronie.
- Zasada działania: dioda świeci w podczerwieni. Odbiornik 38 kHz ją usłyszy dopiero, gdy mrugasz nią z tą częstotliwością. Stałe HIGH jest dla niego ciemnością. Dla aparatu telefonu stałe HIGH jest fioletową kropką.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Długość fali | około 940 nm |
| Prąd | przez rezystor, zwykle 220 Ω z 5 V. Bez rezystora dioda ginie |
| Nośna | 38 kHz, żeby dogadać się z `ir-receiver` |
| Polaryzacja | dłuższa nóżka to anoda. Na module jest napis S i − |

## Budowa i pinout

![Dioda IR: anoda i katoda](../images/ir-transmitter-pinout.svg)

Goła dioda: dłuższa nóżka do rezystora i GPIO, krótsza do masy. Moduł: S, masa, czasem VCC.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| A | dłuższa nóżka albo S | anoda, przez rezystor |
| K | krótsza nóżka albo − | katoda do masy |

## Zasada działania, krok po kroku

1. GPIO mruga diodą około 38 tysięcy razy na sekundę przez czas bitu.
2. Przerwa bez światła jest zerem albo odstępem, zależnie od protokołu.
3. Odbiornik po drugiej stronie widzi obwiednię.

## Schemat podłączenia

![Uno: D3 przez 220 Ω do diody IR](../images/ir-transmitter-wiring.svg)

Na D3, bo IRremote w wersji 3 lubi ten pin do nadawania na Uno. Rezystor 220 Ω w szeregu.

| Arduino Uno | Nadajnik IR | Uwagi |
| --- | --- | --- |
| D3 | anoda | przez 220 Ω |
| GND | katoda | krótsza nóżka |

Okablowanie i schemat ideowy: [lekcja 17](/pl/components/17-laser-and-ir-remote/).

## Przykładowy kod

Biblioteka IRremote, obiekt nadajnika. Sam `digitalWrite` zapala diodę, ale odbiornik 38 kHz jej nie uzna.

```cpp
#include <IRremote.hpp>

void setup() {
  IrSender.begin(3);
}

void loop() {
  IrSender.sendNEC(0x00, 0x45, 0);
  delay(500);
}
```

Aparat pokazuje błysk, a drugi Uno z `ir-receiver` wypisuje `45` HEX, jeśli protokół NEC i adres pasują do twojego odbiornika. Sam błysk bez odczytu znaczy, że nośnej nie ma albo celujesz obok.

## Ograniczenia i problemy

- Bez rezystora dioda żyje krótko.
- Stałe świecenie nie jest komendą.
- Szkło i słońce osłabiają łączność tak samo jak przy pilocie.

## Zastosowania

- Własna komenda do drugiego zestawu.
- Bariera, gdy odbiornik stoi naprzeciw diody.

## Źródła

- Lekcja w tym repozytorium: [lekcja 17](/pl/components/17-laser-and-ir-remote/).
