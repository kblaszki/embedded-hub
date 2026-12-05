# Czujnik dźwięku

## Podstawowe informacje

- Nazwa: moduł mikrofonu z progiem.
- Model: płytka z zestawu Uno albo ESP32, mikrofon elektretowy i komparator.
- Typ: sensor.
- Zastosowanie: klaśnięcie, próg hałasu. Nie rejestruje mowy.
- Zasada działania: mikrofon daje mały sygnał, wzmacniacz podnosi go na AO. Komparator porównuje go z potencjometrem i wystawia DO. DO to fakt „było głośno”, nie kształt fali.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| AO | surowy poziom, środek skali w ciszy |
| DO | próg z potencjometru |
| Pasmo | wystarczy do klaśnięcia. Nie do hi-fi |

## Budowa i pinout

![Czujnik dźwięku: VCC, GND, AO, DO](../images/sound-sensor-pinout.svg)

Cztery piny: VCC, GND, AO, DO. Potencjometr kręci tylko DO. Mikrofon jest od strony otworu.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | 5 V |
| GND | napis GND | masa |
| AO | napis AO | poziom do A0 |
| DO | napis DO | próg klaśnięcia |

## Zasada działania, krok po kroku

1. Dźwięk rusza membranę mikrofonu.
2. AO wychyla się od środka skali.
3. Gdy wychylenie minie próg, DO zmienia stan na chwilę.

## Schemat podłączenia

![Uno: A0 do AO, D2 do DO](../images/sound-sensor-wiring.svg)

AO na A0, DO na D2. Klaśnięcie jest krótkie. Przy samym DO użyj przerwania albo czytaj często.

| Arduino Uno | Czujnik dźwięku | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | masa |
| A0 | AO | poziom |
| D2 | DO | próg |

Okablowanie i schemat ideowy: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).

## Przykładowy kod

AO mówi, jak głośno. DO jest dodatkiem.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  int raw = analogRead(A0);
  Serial.print(raw);
  Serial.print(" ");
  Serial.println(digitalRead(2) == LOW ? "loud" : "-");
  delay(20);
}
```

W ciszy liczba siedzi koło środka i lekko drży. Klaśnięcie ją wyrzuca i na chwilę daje `loud`, jeśli próg jest ustawiony. Stałe `loud` to potencjometr za czuły. Płaska linia to AO na zasilaniu.

## Ograniczenia i problemy

- Nie rozróżnia słów.
- Wiatrak obok trzyma DO w alarmie.
- AO z modułu 5 V nie wchodzi w ESP32 bez dzielnika albo zasilania 3,3 V.

## Zastosowania

- Przełącznik na klaśnięcie.
- Kontrolka hałasu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 21](/pl/components/21-light-flame-and-sound-sensors/).
