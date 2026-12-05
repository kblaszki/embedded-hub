# Silnik DC 130

## Podstawowe informacje

- Nazwa: mały silnik DC.
- Model: rozmiar 130.
- Typ: aktuator.
- Zastosowanie: wiatraczek, wibracja, mały napęd w jedną stronę.
- Zasada działania: napięcie na dwóch przewodach kręci wałem. Kierunek odwracasz zamianą przewodów. Z GPIO kręci go dopiero tranzystor, bo prąd startu jest za duży na pin.
- Producent: silnik z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 3–6 V |
| Prąd | zależy od obciążenia. Start i blokada są dużo wyższe niż bieg jałowy |
| Wyprowadzenia | dwa przewody, bez polaryzacji nadrukowanej |

## Budowa i pinout

![Silnik 130: dwa przewody](../images/dc-motor-130-pinout.svg)

Dwa miękkie przewody z tylnej ścianki. Nie ma pinu sygnałowego.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| + | jeden przewód | do plusa zasilania silnika |
| − | drugi przewód | do kolektora tranzystora albo do mostka |

## Zasada działania, krok po kroku

1. Zasilanie silnika jest osobną szyną 5 V.
2. Tranzystor NPN zwiera minus silnika do masy, gdy na bazie jest sygnał.
3. PWM na bazie, przez rezystor 1 kΩ, zmienia prędkość.

## Schemat podłączenia

![S8050 włącza silnik 130](../images/dc-motor-130-wiring.svg)

Układ z lekcji 06: D5 przez 1 kΩ na bazę S8050, emiter do masy, kolektor do minusa silnika, plus silnika do zewnętrznych 5 V. Dioda gasząca równolegle do silnika, katodą do plusa, przedłuża życie tranzystora.

| Arduino Uno | Silnik DC 130 | Uwagi |
| --- | --- | --- |
| D5 | baza S8050 | przez 1 kΩ |
| GND | emiter i minus zasilania | wspólna masa |
| zewn. 5V | plus silnika | nie z GPIO |
| kolektor | minus silnika | klucz dolny |

Okablowanie i schemat ideowy: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).

## Przykładowy kod

Sterujesz bazą tranzystora, nie silnikiem. Biblioteka nie jest potrzebna.

```cpp
void setup() {
  pinMode(5, OUTPUT);
}

void loop() {
  analogWrite(5, 180);
  delay(1000);
  analogWrite(5, 0);
  delay(1000);
}
```

Silnik kręci się i staje. Stoi przy ciepłym układzie: zła nóżka tranzystora albo brak zasilania na plusie. Resetuje się Uno: silnik wisi na pinie 5 V płytki.

## Ograniczenia i problemy

- Prąd zatrzymania przekracza to, co S8050 znosi długo. Nie trzymaj wału.
- Bez diody gaszącej szpilka z cewki ubija tranzystor.
- Jeden tranzystor nie odwraca kierunku. Do dwóch stron potrzebny jest mostek.

## Zastosowania

- Mały napęd w jedną stronę.
- Wibracja.

## Źródła

- Lekcja w tym repozytorium: [lekcja 06](/pl/components/06-transistors-and-dc-motors/).
