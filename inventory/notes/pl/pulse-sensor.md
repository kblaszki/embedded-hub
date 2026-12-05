# Pulsometr na palec

## Podstawowe informacje

- Nazwa: optyczny czujnik tętna.
- Model: moduł z zieloną diodą i fotodetektorem, klasa zestawów na palec.
- Typ: sensor.
- Zastosowanie: przebieg tętna z palca, prosty licznik uderzeń.
- Zasada działania: zielone światło odbija się od krwi w palcu. Fotodetektor widzi, jak to odbicie pulsuje. Wyjście jest falą analogową, nie gotowym BPM.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V na module z zestawu. Część płytek jest tylko na 3,3 V. Sprawdź nadruk |
| Interfejs | analogowy S |
| Sygnał | fala wokół środka skali, mniej więcej raz na uderzenie serca |
| Częstotliwość próbkowania | wystarcza 50–100 Hz |

## Budowa i pinout

![Pulsometr: plus, minus, S](../images/pulse-sensor-pinout.svg)

Trzy przewody albo trzy piny: plus, minus i S. Strona z diodą przykładasz do opuszki. Ruch palca jest głośniejszy niż samo tętno.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| + | czerwony albo napis + | zasilanie |
| − | czarny albo GND | masa |
| S | fioletowy albo napis S | fala do A0 |

## Zasada działania, krok po kroku

1. Dioda świeci w palec.
2. Ilość odbitego światła zmienia się z napływem krwi.
3. Wzmacniacz na płytce wystawia falę na S.
4. Szukasz szczytów fali. Odstęp między szczytami to czas między uderzeniami.

## Wzory

Gdy znasz odstęp `dt` w milisekundach między dwoma szczytami:

`bpm = 60000 / dt`

Sam `analogRead` tego nie liczy. Najpierw musisz uczciwie znaleźć szczyt, powyżej progu i z martwym czasem około 300 ms, żeby jedno uderzenie nie policzyło się dwa razy.

## Schemat podłączenia

![Uno: A0 do S](../images/pulse-sensor-wiring.svg)

S na A0. Palec trzymaj nieruchomo. Światło z lampy prosto w czujnik podnosi całą falę.

| Arduino Uno | Pulsometr na palec | Uwagi |
| --- | --- | --- |
| 5V | + | zasilanie, jeśli płytka jest na 5 V |
| GND | − | wspólna masa |
| A0 | S | fala |

Okablowanie i schemat ideowy: [lekcja 24](/pl/components/24-ultrasonic-hcsr04-and-pulse/).

## Przykładowy kod

Ten szkic tylko rysuje falę w Serialu. Biblioteka nie jest potrzebna do zobaczenia tętna. BPM dokładasz, gdy szczyty są stabilne.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println(analogRead(A0));
  delay(10);
}
```

W ploterze szeregowym widać falę około raz na sekundę, gdy palec leży spokojnie. Płaska linia to brak kontaktu albo zły pin. Linia przy 0 albo przy 1023 to nasycenie: zasłoń czujnik albo zmniejsz nacisk.

## Ograniczenia i problemy

- Ruch ręki jest większy niż tętno i psuje szczyty.
- Zimny palec i lakier na paznokciu osłabiają sygnał.
- To nie jest pomiar medyczny.

## Zastosowania

- Wizualizacja tętna na wykresie.
- Miganie diody w rytm szczytów.

## Źródła

- Lekcja w tym repozytorium: [lekcja 24](/pl/components/24-ultrasonic-hcsr04-and-pulse/).
