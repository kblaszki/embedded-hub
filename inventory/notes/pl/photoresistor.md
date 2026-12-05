# Fotorezystor

## Podstawowe informacje

- Nazwa: fotorezystor.
- Model: LDR z zestawu, goły albo na płytce z komparatorem. Sprawdź, czy masz dwie nóżki, czy cztery piny.
- Typ: sensor.
- Zastosowanie: próg jasno / ciemno, nie luksomierz.
- Zasada działania: im jaśniej, tym mniejsza rezystancja. Goły element nic nie wystawia, dopóki nie zrobisz dzielnika z 10 kΩ. Płytka z AO ma ten dzielnik wlutowany.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Polaryzacja | brak |
| Dzielnik | 10 kΩ do masy, fotorezystor do 5 V, węzeł na A0 |
| Moduł | VCC, GND, AO, czasem DO |
| Jednostka | surowy ADC |

## Budowa i pinout

![Fotorezystor: dwie nóżki albo VCC, AO, GND](../images/photoresistor-pinout.svg)

Goły: dwie nóżki, dowolna do 5 V, druga do węzła. Moduł: napisy VCC, GND, AO. DO to próg potencjometru i gubi informację, jak jasno jest.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| A | jedna nóżka albo VCC modułu | 5 V |
| B | druga nóżka albo AO | węzeł do A0 |
| GND | koniec rezystora 10 kΩ albo GND modułu | masa |

## Zasada działania, krok po kroku

1. Światło zmniejsza rezystancję LDR.
2. Napięcie węzła przy LDR na górze dzielnika rośnie, gdy robi się jaśniej.
3. Zasłonięcie palcem zrzuca odczyt.

## Schemat podłączenia

![Dzielnik LDR na A0](../images/photoresistor-wiring.svg)

Goły element: 5 V, LDR, A0, rezystor 10 kΩ, GND. Moduł: VCC, GND, AO na A0.

| Arduino Uno | Fotorezystor | Uwagi |
| --- | --- | --- |
| 5V | VCC albo nóżka | góra |
| A0 | AO albo węzeł | odczyt |
| GND | GND | dół dzielnika |

Okablowanie i schemat ideowy: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).

## Przykładowy kod

Sam `analogRead`. Próg 600 ustaw po zasłonięciu i po świetle lampy.

```cpp
void setup() { Serial.begin(9600); }

void loop() {
  int raw = analogRead(A0);
  Serial.println(raw > 600 ? "light" : "dark");
  delay(200);
}
```

Zasłonięcie palcem zmienia słowo. Jeśli jest odwrotnie, LDR jest na dole dzielnika: zamień nierówność. Liczba, która nie drgnie, to A0 na szynie, nie na węźle.

## Ograniczenia i problemy

- Wolna reakcja, dziesiątki milisekund. To nie jest fotodioda do pilota.
- Lampa biurkowa i słońce dają inny próg. Ustawiasz go w miejscu pracy.
- Brak skali w luksach bez wzorcowania.

## Zastosowania

- Włączenie lampki po zmroku.
- Wykrycie zasłonięcia czujnika dłonią.

## Źródła

- Lekcja w tym repozytorium: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).
