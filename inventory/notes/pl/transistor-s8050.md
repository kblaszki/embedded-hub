# S8050 NPN

## Podstawowe informacje

- Nazwa: tranzystor NPN małej mocy.
- Model: S8050 w obudowie TO-92.
- Typ: tranzystor.
- Zastosowanie: klucz dolny do silnika 130 i wiatraka.
- Zasada działania: mały prąd bazy puszcza duży prąd z kolektora do emitera. Emiter siada na masie. Obciążenie wisi między plusem zasilania a kolektorem.
- Producent: układ S8050. Marka na zestawie zwykle nie jest podana.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Układ nóżek | płaską ścianką do siebie, nóżki w dół: E, B, C od lewej |
| Prąd bazy | około 4,3 mA przez 1 kΩ z 5 V |
| Prąd kolektora | w impulsie setki mA. Długotrwały prąd zwartego silnika 130 jest powyżej tego, co obudowa odda |
| Napięcie | logika 5 V albo 3,3 V na bazie przez rezystor. Obciążenie z osobnej szyny |

## Budowa i pinout

![S8050: E, B, C](../images/transistor-s8050-pinout.svg)

Patrzysz na płaską ściankę. Od lewej emiter, baza, kolektor. Napis S8050 jest na tej ściance.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| E | lewa nóżka | emiter do GND |
| B | środkowa | baza przez 1 kΩ |
| C | prawa nóżka | kolektor do minusa obciążenia |

## Zasada działania, krok po kroku

1. Prąd bazy wpływa do środkowej nóżki.
2. Kolektor ściąga minus obciążenia do masy.
3. Bez prądu bazy obciążenie jest odcięte.

## Schemat podłączenia

![Klucz dolny S8050](../images/transistor-s8050-wiring.svg)

D5 przez `resistor-1k` na bazę. Emiter i masa zasilania obciążenia razem z GND Uno. Dioda gasząca równolegle do silnika, katodą do plusa.

| Arduino Uno | S8050 NPN | Uwagi |
| --- | --- | --- |
| D5 | baza | przez 1 kΩ |
| GND | emiter | masa |
| minus silnika | kolektor | obciążenie |

Okablowanie i schemat ideowy: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).

## Przykładowy kod

Sterujesz bazą. PWM na D5 zmienia średni prąd.

```cpp
void setup() { pinMode(5, OUTPUT); }

void loop() {
  digitalWrite(5, HIGH);
  delay(1000);
  digitalWrite(5, LOW);
  delay(1000);
}
```

Obciążenie włącza się i gaśnie. Ciągle włączone przy LOW na D5: kolektor zwarty do masy albo zła nóżka. Nie włącza się, a baza ma napięcie: emiter nie jest na masie albo to S8550, nie S8050.

## Ograniczenia i problemy

- Bez rezystora bazy pin podaje prąd wprost w złącze.
- Silnik bez diody gaszącej ubija tranzystor przy wyłączaniu.
- To nie jest mostek. Kierunek silnika jest jeden.

## Zastosowania

- Włączanie `dc-motor-130` i `fan-dc-small`.

## Źródła

- Lekcja w tym repozytorium: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).
