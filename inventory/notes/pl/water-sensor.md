# Czujnik wody / deszczu

## Podstawowe informacje

- Nazwa: czujnik wody na odsłoniętych ścieżkach.
- Model: płytka z grzebieniem ścieżek plus, często, mały moduł z komparatorem. W zestawie bywa sama sonda.
- Typ: sensor.
- Zastosowanie: wykrycie deszczu albo poziomu, który doszedł do ścieżek.
- Zasada działania: sucha płytka prawie nie przewodzi. Woda między ścieżkami obniża rezystancję i napięcie dzielnika się zmienia. To nie jest pomiar w litrach.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V, i tylko na czas pomiaru |
| Interfejs | analogowy S albo AO. DO, gdy jest komparator |
| Wyjście | surowy ADC, próg dobierasz sam |
| Trwałość ścieżek | elektroliza zjada miedź, gdy zasilanie wisi stale |

## Budowa i pinout

![Czujnik wody: VCC, S, GND](../images/water-sensor-pinout.svg)

Sonda ma dwie albo trzy końcówki: plus, sygnał, minus. Moduł komparatora, jeśli jest dokręcony, ma VCC, GND, AO, DO. Elektronika zostaje ponad wodą. W wodzie są tylko ścieżki.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | plus sondy albo VCC modułu | zasilanie włączane z GPIO na czas pomiaru |
| S | sygnał sondy albo AO | napięcie zależne od wody |
| GND | minus | masa |

## Zasada działania, krok po kroku

1. Na czas pomiaru podajesz 5 V na plus sondy.
2. Woda między ścieżkami zmienia rezystancję.
3. Czytasz A0 i zaraz wyłączasz zasilanie sondy.
4. Próg między „sucho” a „mokro” wyznaczasz raz, patrząc na liczby.

## Schemat podłączenia

![Uno: D7 zasila sondę, A0 czyta S](../images/water-sensor-wiring.svg)

Plus sondy bierz z D7, nie z 5 V na stałe. Sonda wtedy żyje dłużej. S idzie na A0.

| Arduino Uno | Czujnik wody / deszczu | Uwagi |
| --- | --- | --- |
| D7, wyjście | VCC | HIGH tylko na 10 ms pomiaru |
| GND | GND | wspólna masa |
| A0 | S | odczyt |

Okablowanie i schemat ideowy: [lekcja 23](/pl/components/23-water-soil-and-pir-sensors/).

## Przykładowy kod

Interfejs analogowy. Biblioteka nie jest potrzebna. Zasilanie z pinu ogranicza korozję.

```cpp
constexpr uint8_t PIN_PWR = 7;

int readWater() {
  digitalWrite(PIN_PWR, HIGH);
  delay(10);
  int raw = analogRead(A0);
  digitalWrite(PIN_PWR, LOW);
  return raw;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_PWR, OUTPUT);
}

void loop() {
  int raw = readWater();
  Serial.println(raw > 400 ? "wet" : "dry");
  delay(1000);
}
```

Próg 400 jest punktem startowym, nie stałą fizyczną. Najpierw wypisz surowe liczby na sucho i po zanurzeniu, potem przesuń próg między nie. `wet` znaczy „ścieżki przewodzą”, nie „jest 2 cm wody”.

## Ograniczenia i problemy

- Stałe 5 V na ścieżkach zjada miedź w ciągu dni.
- Czysta destylowana woda prawie nie przewodzi i wygląda jak sucha płytka.
- Błoto i kamień zostawiają przewodzenie po osuszeniu.
- Elektronika modułu w wodzie kończy pomiar na stałe.

## Zastosowania

- Alarm deszczu na parapecie.
- Sygnał, że woda doszła do kreski w zbiorniku.

## Źródła

- Lekcja w tym repozytorium: [lekcja 23](/pl/components/23-water-soil-and-pir-sensors/).
