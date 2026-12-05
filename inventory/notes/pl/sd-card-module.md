# Moduł karty SD

## Podstawowe informacje

- Nazwa: czytnik karty microSD.
- Model: mała płytka SPI z gniazdem.
- Typ: pamięć.
- Zastosowanie: zapis logu, którego SRAM Uno nie pomieści.
- Zasada działania: karta mówi po SPI. Każde urządzenie na tej magistrali ma własny CS. Zapis kończysz `close()`, inaczej ostatnie bajty zostają w buforze.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | logika 3,3 V. Część płytek ma stabilizator i wtedy VCC może być 5 V. Sprawdź, czy na płytce jest AMS1117 albo podobny |
| Interfejs | SPI, CS osobny od RC522 |
| System plików | FAT16 albo FAT32. Świeżą kartę sformatuj w FAT |
| Prąd | dziesiątki mA przy zapisie |

## Budowa i pinout

![Moduł SD: CS, MOSI, MISO, SCK, VCC, GND](../images/sd-card-module-pinout.svg)

Piny są podpisane: CS, MOSI, MISO, SCK, VCC, GND. Kolejność na taśmie bywa inna niż na RC522. Czytaj napisy.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | 3,3 V, albo 5 V gdy jest stabilizator |
| GND | napis GND | masa |
| CS | napis CS | wybór karty, D4 gdy RC522 siedzi na D10 |
| MOSI | napis MOSI | D11 |
| MISO | napis MISO | D12 |
| SCK | napis SCK albo CLK | D13 |

## Zasada działania, krok po kroku

1. Przed `SD.begin` podnosisz CS wszystkich innych urządzeń SPI, żeby nie mówiły naraz.
2. `SD.begin(cs)` montuje FAT.
3. Otwierasz plik, piszesz, zamykasz.

## Schemat podłączenia

![Uno: SPI, CS na D4](../images/sd-card-module-wiring.svg)

CS na D4, żeby nie kłócił się z CS czytnika RFID na D10. Wspólne SCK, MOSI, MISO.

| Arduino Uno | Moduł karty SD | Uwagi |
| --- | --- | --- |
| 5V albo 3.3V | VCC | 5V tylko ze stabilizatorem na płytce |
| GND | GND | wspólna masa |
| D13 | SCK | wspólny SPI |
| D11 | MOSI | wspólny SPI |
| D12 | MISO | wspólny SPI |
| D4 | CS | osobny od RC522 |

Okablowanie i schemat ideowy: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).

## Przykładowy kod

Biblioteka SD jest w Arduino IDE. `file.close()` jest częścią zapisu, nie porządkiem na koniec programu.

```cpp
#include <SPI.h>
#include <SD.h>

void setup() {
  Serial.begin(9600);
  pinMode(10, OUTPUT);
  digitalWrite(10, HIGH);
  if (!SD.begin(4)) {
    Serial.println("no card");
    return;
  }
  File file = SD.open("LOG.TXT", FILE_WRITE);
  if (file) {
    file.println("ok");
    file.close();
  }
}

void loop() {}
```

`no card` oznacza zły CS, złą kartę, zły FAT albo brak zasilania. Plik `LOG.TXT` z linijką `ok` oznacza, że zapis się domknął. Pusty plik po resecie w trakcie `print` bez `close` to obcięty bufor.

## Ograniczenia i problemy

- Karta sformatowana exFAT albo NTFS nie wstanie na tej bibliotece.
- Wyjęcie karty w trakcie zapisu urywa system plików.
- Część płytek nie puszcza MISO i blokuje RC522 na tej samej magistrali.
- 5 V na płytkę bez translatora poziomów niszczy kartę.

## Zastosowania

- Log temperatury.
- Zapis UID obok czytnika, gdy magistrala już działa solo.

## Źródła

- Lekcja w tym repozytorium: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).
