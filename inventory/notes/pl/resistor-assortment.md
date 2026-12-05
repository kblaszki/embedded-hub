# Zestaw rezystorów

## Podstawowe informacje

- Nazwa: mieszanka rezystorów.
- Model: torebka z zestawu Uno, typowo od 220 Ω w górę. Nie ma tu jednej wartości.
- Typ: element pasywny.
- Zastosowanie: dobranie wartości, której nie ma w osobnych workach 220 Ω, 1 kΩ i 10 kΩ.
- Zasada działania: każdy rezystor w torebce jest zwykłym rezystorem. Zanim go włożysz, czytasz paski. Opakowanie nie pilnuje, żebyś wziął właściwy.
- Producent: zestaw, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Zawartość | mieszane wartości, zwykle 0,25 W |
| Tolerancja | zwykle 5 %, pasek złoty |
| Identyfikacja | paski, nie miejsce w torebce |

## Budowa i pinout

Brak wspólnego pinoutu. Każdy element ma dwie nóżki i paski.

## Zasada działania, krok po kroku

1. Odczytujesz paski od końca bliższego krawędzi.
2. Dwie pierwsze cyfry, trzeci pasek to liczba zer, złoty to 5 %.
3. W razie wątpliwości mierzysz omomierzem.

## Schemat podłączenia

Wartość wynika z układu: 220 Ω przy diodzie, 1 kΩ przy bazie, 10 kΩ w dzielniku.

Okablowanie i schemat ideowy: [lekcja 01](/pl/components/01-breadboard-led-resistor/).

## Przykładowy kod

Brak kodu.

Pomiar omomierzem zgadza się z paskami, zanim element wejdzie w układ. Rozjazd o rząd wielkości to zły koniec odczytu pasków.

## Ograniczenia i problemy

- Torebka miesza wartości. Nie bierz „tego z brzegu”.
- Moc 0,25 W nie wystarczy tam, gdzie na rezystorze odkłada się kilka woltów przy dużym prądzie.

## Zastosowania

- Zapas wartości spoza trzech osobnych nominałów.

## Źródła

- Lekcja w tym repozytorium: [lekcja 01](/pl/components/01-breadboard-led-resistor/).
