# Czujnik przeszkody IR

## Podstawowe informacje

- Nazwa: odbiciowy czujnik przeszkody.
- Model: para dioda IR i fototranzystor na płytce z potencjometrem, klasa KY-032.
- Typ: sensor.
- Zastosowanie: wykrycie, że coś jest kilka centymetrów przed robotem.
- Zasada działania: dioda świeci w podczerwieni, fototranzystor patrzy, czy światło wróciło. To nie jest pomiar centymetrów. Jest albo odbicie powyżej progu, albo go nie ma.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Interfejs | DO cyfrowe. AO, jeśli płytka je ma |
| Zasięg | kilka centymetrów, kręcony potencjometrem |
| Kąt | wąski, na wprost diody |

## Budowa i pinout

![IR przeszkoda: VCC, OUT, GND](../images/obstacle-ir-pinout.svg)

Dwie diody patrzą w tę samą stronę: jedna nadaje, druga odbiera. Piny to VCC, GND i OUT albo DO. Potencjometr jest od strony ścieżek.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | zasilanie 5 V |
| OUT | napis OUT albo DO | próg odbicia |
| GND | napis GND | masa |

## Zasada działania, krok po kroku

1. Dioda IR świeci ciągle albo impulsami, zależnie od płytki.
2. Jasna przeszkoda odbija część światła do fototranzystora.
3. Komparator przełącza OUT, gdy odbicia jest dość.

## Schemat podłączenia

![Uno: D2 do OUT](../images/obstacle-ir-wiring.svg)

OUT na D2. Czarna albo przezroczysta przeszkoda odbija słabo i wygląda jak pusta przestrzeń.

| Arduino Uno | Czujnik przeszkody IR | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | OUT | przeszkoda |

Okablowanie i schemat ideowy: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).

## Przykładowy kod

Odczyt cyfrowy. Biblioteka nie jest potrzebna.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  Serial.println(digitalRead(2) == LOW ? "near" : "far");
  delay(50);
}
```

Na większości tych płytek LOW oznacza „coś jest”. Potencjometr ustaw tak, żeby pusta przestrzeń była `far`, a dłoń w wybranej odległości `near`.

## Ograniczenia i problemy

- Czerń, szkło i ostre skosy nie odbijają w stronę odbiornika.
- Słońce i inny nadajnik IR oszukują próg.
- Potencjometr na maksimum daje stały alarm.

## Zastosowania

- Zatrzymanie robota przed ścianą.
- Wykrycie dłoni przy krawędzi.

## Źródła

- Lekcja w tym repozytorium: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).
