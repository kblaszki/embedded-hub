# LED dwukolorowa

## Podstawowe informacje

- Nazwa: dioda dwukolorowa, drugi wariant w zestawie.
- Model: albo trzy nóżki ze wspólną elektrodą, albo dwie nóżki i kolor zależny od kierunku prądu.
- Typ: dioda.
- Zastosowanie: dwa kolory. Wariant dwunóżkowy nie świeci obu naraz.
- Zasada działania: przy dwóch nóżkach dwie diody są przeciwsobnie. Prąd w jedną stronę zapala jedną barwę, w drugą drugą. Przy trzech nóżkach jest jak `led-dual-3mm-cc`, tylko rozmiar i wspólna elektroda mogą być inne.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| 2 nóżki | kolor od kierunku, jeden rezystor 220 Ω |
| 3 nóżki | wspólna elektroda plus dwa kanały |
| Prąd | ograniczony rezystorem |

## Budowa i pinout

![Dwukolorowa: kierunek prądu albo trzy nóżki](../images/led-dual-color-pinout.svg)

Policz nóżki. Dwie: szeregowo z 220 Ω między pinem a masą, a drugi kolor uzyskasz, zamieniając końce albo dając drugi pin po drugiej stronie rezystora w układzie mostka z dwóch pinów. Trzy: jak dwukolorowa 3 mm.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| A | jedna nóżka albo kanał 1 | pierwsza barwa |
| B | druga nóżka albo kanał 2 | druga barwa albo wspólna |

## Zasada działania, krok po kroku

1. Ustalasz, czy nóżki są dwie, czy trzy.
2. Przy dwóch: prąd w jedną stronę, rezystor w szeregu.
3. Odwrotny kierunek zmienia barwę.

## Schemat podłączenia

![D8 przez 220 Ω](../images/led-dual-color-wiring.svg)

Bezpieczny wariant dwunóżkowy: D8, 220 Ω, dioda, GND. Drugą barwę sprawdzasz, zamieniając diodę. Mostek z D8 i D9 wymaga rezystora w szeregu i nigdy obu pinów na HIGH bez niego.

| Arduino Uno | LED dwukolorowa | Uwagi |
| --- | --- | --- |
| D8 | nóżka A | przez 220 Ω |
| GND | nóżka B | jedna barwa |

Okablowanie i schemat ideowy: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).

## Przykładowy kod

Jedna barwa. Drugą sprawdzasz odwrotnym włożeniem, jeśli są dwie nóżki.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(400);
  digitalWrite(8, LOW);
  delay(400);
}
```

Jedna barwa przy HIGH. Po odwróceniu diody druga barwa. Brak obu: brak rezystora w przeszłości albo zła nóżka przy wersji trzy pinowej.

## Ograniczenia i problemy

- Dwie nóżki nie zrobią dwóch kolorów naraz.
- Dwa piny GPIO bez rezystora, oba HIGH, zwierają piny przez diody.

## Zastosowania

- Wskaźnik kierunku albo stanu dwubitowego.

## Źródła

- Lekcja w tym repozytorium: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).
