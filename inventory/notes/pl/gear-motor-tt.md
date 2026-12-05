# Silnik TT z przekładnią

## Podstawowe informacje

- Nazwa: silnik DC z żółtą przekładnią.
- Model: klasa TT, 3–6 V.
- Typ: aktuator.
- Zastosowanie: koło robota.
- Zasada działania: napięcie na dwóch blaszkach kręci wałem. Zamiana blach odwraca kierunek. Prędkość wynika z napięcia średniego, czyli z PWM na mostku, nie z GPIO.
- Producent: silnik z zestawu 4WD, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 3–6 V. Pięć–sześć woltów z mostka jest w sam raz |
| Prąd | dziesiątki do kilkuset mA, więcej przy zablokowanym kole |
| Wyprowadzenia | dwie blaszki. Brak plusa na obudowie |
| Wał | pod oponę `tire-tt` i tarczę `encoder-disc-tt` |

## Budowa i pinout

![Silnik TT: dwie blaszki](../images/gear-motor-tt-pinout.svg)

Dwie blaszki z tyłu żółtej obudowy. Przewody lutujesz albo wpinasz w kostkę. Nie ma trzeciego przewodu enkodera. Tarcza, jeśli jest, wymaga osobnego czujnika szczelinowego.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| M+ | jedna blaszka | do OUT mostka |
| M− | druga blaszka | do drugiego OUT tego samego kanału |

## Zasada działania, krok po kroku

1. Mostek podaje napięcie na dwie blaszki.
2. Wał kręci się w stronę wynikającą z polaryzacji.
3. PWM zmniejsza średnie napięcie i zwalnia koło.

## Schemat podłączenia

![Wyjście mostka do silnika TT](../images/gear-motor-tt-wiring.svg)

Lewy silnik na OUT1 i OUT2, prawy na OUT3 i OUT4. GPIO nie dotyka silnika.

| L298N | Silnik TT z przekładnią | Uwagi |
| --- | --- | --- |
| L298N OUT1 | blaszka A | lewy silnik |
| L298N OUT2 | blaszka B | lewy silnik |

Okablowanie i schemat ideowy: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).

## Przykładowy kod

Silnik nie ma własnego kodu. Sterujesz mostkiem, jak w nocie `l298n-motor-driver`.

```cpp
void setup() {
  pinMode(4, OUTPUT);
  pinMode(7, OUTPUT);
  pinMode(5, OUTPUT);
  digitalWrite(4, HIGH);
  digitalWrite(7, LOW);
  analogWrite(5, 150);
}

void loop() {}
```

Koło się kręci. Zły kierunek naprawiasz zamianą dwóch przewodów tego silnika. Stoi i mostek jest ciepły: koło zablokowane albo zwarte blaszki.

## Ograniczenia i problemy

- 6 V na stałe przy zablokowanym kole grzeje uzwojenie.
- Zasilanie wprost z pinu Arduino resetuje płytkę.
- Przekładnia plastikowa nie znosi osiowego uderzenia.

## Zastosowania

- Cztery koła robota, po dwa silniki na kanał L298N.

## Źródła

- Lekcja w tym repozytorium: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).
