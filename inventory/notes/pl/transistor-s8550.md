# S8550 PNP

## Podstawowe informacje

- Nazwa: tranzystor PNP, para do S8050.
- Model: S8550, TO-92.
- Typ: tranzystor.
- Zastosowanie: klucz górny, gdy obciążenie ma mieć minus na stałe na masie.
- Zasada działania: przewodzi, gdy baza jest niżej niż emiter. Prąd bazy wypływa z bazy, nie wpływa. Emiter jest od strony plusa. Szkic z S8050 włączony bez zmian tu nie zadziała.
- Producent: układ S8550.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Układ nóżek | E, B, C od lewej, płaska ścianka do ciebie |
| Załączenie | baza ściągnięta w dół przez rezystor |
| Emiter | do plusa obciążenia |
| Różnica wobec S8050 | odwrócony kierunek prądu bazy i miejsce emitera |

## Budowa i pinout

![S8550: E, B, C, emiter na plusie](../images/transistor-s8550-pinout.svg)

Ta sama kolejność E-B-C co S8050. Różnicę widać po napisie S8550 i po tym, że emiter idzie do plusa, nie do masy.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| E | lewa nóżka | emiter do plusa |
| B | środkowa | baza przez 1 kΩ do GPIO |
| C | prawa nóżka | kolektor do plusa obciążenia |

## Zasada działania, krok po kroku

1. Emiter siedzi na plusie szyny.
2. GPIO przez 1 kΩ ściąga bazę w dół i tranzystor przewodzi.
3. HIGH na GPIO, blisko napięcia emitera, wyłącza klucz.

## Schemat podłączenia

![Klucz górny S8550](../images/transistor-s8550-wiring.svg)

Przy zasilaniu obciążenia z 5 V Uno klucz górny działa, bo HIGH na bazie jest równy emiterowi. Przy obciążeniu z 9 V sam GPIO 5 V nie wyłączy PNP do końca. Zostań przy 5 V.

| Arduino Uno | S8550 PNP | Uwagi |
| --- | --- | --- |
| 5V | emiter | plus |
| D5 | baza | przez 1 kΩ. LOW włącza |
| kolektor | plus obciążenia | obciążenie drugim końcem do GND |

Okablowanie i schemat ideowy: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).

## Przykładowy kod

LOW włącza. To jest odwrotnie niż przy S8050.

```cpp
void setup() {
  pinMode(5, OUTPUT);
  digitalWrite(5, HIGH);
}

void loop() {
  digitalWrite(5, LOW);
  delay(1000);
  digitalWrite(5, HIGH);
  delay(1000);
}
```

Obciążenie pracuje, gdy pin jest LOW. Jeśli pracuje cały czas, emiter jest na wyższym napięciu niż HIGH pinu i baza nigdy nie dochodzi do emitera.

## Ograniczenia i problemy

- PNP na szynie 9 V sterowany z 5 V zostaje częściowo włączony.
- Zamieniony z S8050 w układzie klucza dolnego nie przewodzi.

## Zastosowania

- Włączenie plusa obciążenia, które ma masę na stałe.

## Źródła

- Lekcja w tym repozytorium: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).
