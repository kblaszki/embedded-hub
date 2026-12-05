# RC522

## Podstawowe informacje

- Nazwa: czytnik kart zbliżeniowych.
- Model: MFRC522, płytka RC522, 13,56 MHz.
- Typ: sensor / czytnik.
- Zastosowanie: odczyt UID karty albo breloka, prosty zamek.
- Zasada działania: czytnik zasila kartę polem i odbiera jej numer. Nie zgaduje, kto trzyma kartę. Dostajesz UID, czyli numer seryjny. Pin opisany SDA to w tym module linia CS interfejsu SPI, nie magistrala I2C.
- Producent: moduł zgodny z RC522. Zestaw nie podaje jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 3,3 V. 5 V na pin zasilania niszczy układ |
| Częstotliwość | 13,56 MHz |
| Interfejs | SPI. SDA oznacza tu CS |
| Zasięg | kilka centymetrów, karta płasko nad anteną |
| Prąd | typowo 20–40 mA w trakcie odczytu |

## Budowa i pinout

![RC522: SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V](../images/rfid-rc522-pinout.svg)

Osiem pinów w rzędzie. Typowa kolejność od lewej: SDA, SCK, MOSI, MISO, IRQ, GND, RST, 3.3V. IRQ zostawiasz wolny. Na Uno linie SPI to D13 SCK, D11 MOSI, D12 MISO.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| SDA | pierwszy, napis SDA | CS, na Uno D10 |
| SCK | drugi | zegar SPI, D13 |
| MOSI | trzeci | dane do czytnika, D11 |
| MISO | czwarty | dane z czytnika, D12 |
| IRQ | piąty | przerwanie, zostaw wolny |
| GND | szósty | masa |
| RST | siódmy | reset, D9 |
| 3.3V | ósmy | zasilanie 3,3 V |

5 V na pin 3.3V kończy czytnik. Na Uno zasilanie bierz wyłącznie z pinu 3.3V.

## Zasada działania, krok po kroku

1. Antena w płytce wytwarza pole 13,56 MHz.
2. Karta w polu odpowiada swoim UID.
3. Mikrokontroler czyta ten numer po SPI.
4. Porównujesz UID z tym, który wcześniej odczytałeś ze swojej karty.

## Schemat podłączenia

![Uno: SPI i 3,3 V do RC522](../images/rfid-rc522-wiring.svg)

Na Uno logika SPI jest 5 V, a RC522 jest 3,3 V. Wiele płytek to znosi przez chwilę na biurku. Do stałej pracy wstaw dzielnik na MOSI, SCK i CS: 1 kΩ od Uno do pinu czytnika i 2 kΩ z pinu czytnika do masy. MISO zostaw wprost, bo to czytnik nadaje w stronę Uno.

| Arduino Uno | RC522 | Uwagi |
| --- | --- | --- |
| 3.3V | 3.3V | nigdy 5V |
| GND | GND | wspólna masa |
| D13 | SCK | zegar |
| D11 | MOSI | do czytnika |
| D12 | MISO | z czytnika |
| D10 | SDA | to jest CS |
| D9 | RST | reset |

Okablowanie i schemat ideowy: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).

## Przykładowy kod

Biblioteka MFRC522. SDA w konstruktorze to CS na D10, drugi argument to RST.

```cpp
#include <SPI.h>
#include <MFRC522.h>

MFRC522 rfid(10, 9);

void setup() {
  Serial.begin(9600);
  SPI.begin();
  rfid.PCD_Init();
}

void loop() {
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) return;
  for (byte i = 0; i < rfid.uid.size; i++) {
    Serial.print(rfid.uid.uidByte[i], HEX);
    Serial.print(" ");
  }
  Serial.println();
  rfid.PICC_HaltA();
}
```

Cztery albo siedem bajtów HEX to UID. Ten sam brelok daje ten sam numer. Pusta linia przez cały czas to złe SPI, brak 3,3 V albo karta za daleko. Numer, który zmienia się co odczyt, to dwie karty w polu naraz.

## Ograniczenia i problemy

- 5 V na zasilaniu niszczy MFRC522.
- Metal pod anteną skraca zasięg do zera.
- Wspólna magistrala z modułem SD bywa zablokowana, gdy czytnik SD nie puszcza MISO. Najpierw uruchom RC522 solo.
- UID da się skopiować. To nie jest silne uwierzytelnienie.

## Zastosowania

- Zamek, który puszcza jeden znany UID.
- Rejestr, kto przyłożył brelok.

## Źródła

- Lekcja w tym repozytorium: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).
