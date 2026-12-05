# Karta RFID

## Podstawowe informacje

- Nazwa: karta zbliżeniowa.
- Model: karta 13,56 MHz pasująca do RC522, zwykle MIFARE Classic.
- Typ: tag, bez pinów.
- Zastosowanie: klucz, który czytnik rozpoznaje po UID.
- Zasada działania: w karcie jest antena i układ bez baterii. Pole czytnika go zasila. Układ odsyła UID. Sama karta nie świeci i nie ma złącza.
- Producent: karta z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Częstotliwość | 13,56 MHz |
| Zasilanie | z pola czytnika, brak baterii |
| UID | zwykle 4 bajty, czasem 7 |
| Interfejs | brak pinów. Mówi tylko do `rfid-rc522` |

## Budowa i pinout

Brak pinów. Przykładasz kartę płasko do anteny, nadrukiem do góry, na kilka centymetrów.

## Zasada działania, krok po kroku

1. Karta wchodzi w pole 13,56 MHz.
2. Układ w karcie budzi się i wysyła UID.
3. Czytnik wypisuje ten numer. Ty decydujesz, czy go wpuścić.

## Schemat podłączenia

Karty nie podłączasz. Okablowanie jest przy `rfid-rc522`.

Okablowanie i schemat ideowy: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).

## Przykładowy kod

Kod jest w czytniku. Ten fragment tylko pokazuje, że UID karty to bajty, które porównujesz.

```cpp
bool sameUid(byte *uid, byte size) {
  const byte mine[4] = {0xDE, 0xAD, 0xBE, 0xEF};
  if (size != 4) return false;
  for (byte i = 0; i < 4; i++) if (uid[i] != mine[i]) return false;
  return true;
}
```

Wstaw tu UID wypisany z twojej karty, nie przykładowe DE AD BE EF. `true` oznacza tę jedną kartę. Druga karta z zestawu ma inny numer.

## Ograniczenia i problemy

- Zgięcie karty urywa antenę w środku i czytnik milknie.
- Dwie karty naraz dają losowy odczyt.
- UID nie jest hasłem. Da się go skopiować na inną kartę.

## Zastosowania

- Klucz do zamka na RC522.

## Źródła

- Lekcja w tym repozytorium: [lekcja 27](/pl/components/27-rfid-rc522-and-sd-card-spi/).
