# Czujnik płomienia

## Podstawowe informacje

- Nazwa: czujnik płomienia.
- Model: moduł z diodą czułą na podczerwień i komparatorem, klasa KY-026.
- Typ: sensor.
- Zastosowanie: wykrycie płomienia w zasięgu wzroku diody, nie pomiar temperatury pomieszczenia.
- Zasada działania: płomień świeci w podczerwieni. Dioda na płytce zamienia to na napięcie, a komparator na próg DO. Światło dzienne i żarówka też bywają widoczne.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Interfejs | AO analogowe i DO cyfrowe |
| Kierunek | czoło diody. Z boku prawie nie widzi |
| Zasięg | dziesiątki centymetrów przy małym płomieniu, zależy od progu |

## Budowa i pinout

![Czujnik płomienia: VCC, GND, AO, DO](../images/flame-sensor-pinout.svg)

Cztery piny: VCC, GND, AO, DO. Dioda odbiorcza jest ciemna i skierowana na wprost. Potencjometr kręci progiem DO.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | zasilanie 5 V |
| GND | napis GND | masa |
| AO | napis AO | surowa jasność w podczerwieni |
| DO | napis DO | próg płomienia |

## Zasada działania, krok po kroku

1. Dioda zbiera podczerwień z kierunku, w który patrzy.
2. AO oddaje, jak silny jest ten sygnał.
3. DO przełącza się, gdy sygnał minie próg potencjometru.

## Schemat podłączenia

![Uno: A0 do AO, D2 do DO](../images/flame-sensor-wiring.svg)

AO na A0, DO na D2. Nie wkładaj diody w płomień. Patrzy z odległości.

| Arduino Uno | Czujnik płomienia | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| A0 | AO | siła sygnału |
| D2 | DO | próg |

Okablowanie i schemat ideowy: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).

## Przykładowy kod

DO czytasz jak zwykły pin. AO mówi, czy próg ma jeszcze zapas.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  Serial.print(analogRead(A0));
  Serial.print(" ");
  Serial.println(digitalRead(2) == LOW ? "flame" : "clear");
  delay(100);
}
```

Na wielu płytkach DO jest LOW, gdy płomień jest widoczny. Sprawdź to zapalniczką z bezpiecznej odległości i zamień warunek, jeśli twoja płytka trzyma HIGH. Sam AO bez DO już wystarcza do progu w kodzie.

## Ograniczenia i problemy

- Słońce, halogen i ognisko w tle dają fałszywy alarm.
- Szyba tłumi podczerwień i czujnik milknie.
- To nie jest czujnik dymu ani termometr.
- Nie zbliżaj laminatu do ognia. Dioda ma patrzeć, nie się palić.

## Zastosowania

- Alarm płomienia w modelu.
- Wykrycie, czy palnik jest zapalony.

## Źródła

- Lekcja w tym repozytorium: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).
