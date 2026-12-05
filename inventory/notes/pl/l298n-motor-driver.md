# L298N

## Podstawowe informacje

- Nazwa: dwukanałowy mostek H.
- Model: moduł L298N.
- Typ: sterownik.
- Zastosowanie: dwa silniki DC, albo jeden silnik krokowy bipolarny, z kierunkiem i prędkością.
- Zasada działania: każdy kanał ma dwa wejścia kierunku i jedno zezwolenie. Zezwolenie z PWM ustawia prędkość. Prąd silnika idzie z zacisku zasilania, nie z GPIO.
- Producent: moduł z zestawu 4WD, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Zasilanie silników | na zacisku oznaczonym +12 V. Praktycznie około 6–12 V. Koszyk 4×AA ma około 6 V |
| Logika | 5 V. Zworka obok zacisku bierze 5 V z wewnętrznego stabilizatora, gdy zasilanie silników jest powyżej około 7 V. Przy 6 V ze zworką bywa za mało i 5 V podajesz z Uno |
| Prąd | moduł grzeje się powyżej około 1 A na kanał. TT na biurku zwykle mieszczą się niżej |
| PWM | ENA i ENB, zworki zdjęte |

## Budowa i pinout

![L298N: ENA, IN1–IN4, ENB i zaciski](../images/l298n-motor-driver-pinout.svg)

Zaciski śrubowe: zasilanie pośrodku, wyjścia silników po bokach. Piny sterujące to ENA, IN1, IN2, IN3, IN4, ENB. Zworka na ENA zwiera zezwolenie na stałe i wtedy PWM nie działa.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| ENA | pin przy IN1 | PWM prędkości lewego kanału, zworka zdjęta |
| IN1 | para kierunku | kierunek, z D4 |
| IN2 | para kierunku | kierunek, z D7 |
| IN3 | para kierunku | kierunek, z D8 |
| IN4 | para kierunku | kierunek, z D12 |
| ENB | pin przy IN4 | PWM prawego kanału, zworka zdjęta |
| +12V | środkowy zacisk | plus zasilania silników |
| GND | środkowy zacisk | masa wspólna z baterią i z Uno |
| OUT1/2 | lewe zaciski | lewy silnik |
| OUT3/4 | prawe zaciski | prawy silnik |

## Zasada działania, krok po kroku

1. IN1 HIGH i IN2 LOW kręcą kanał w jedną stronę. Odwrotnie w drugą. Oba LOW to hamulec albo bieg jałowy, zależnie od stanu ENA.
2. PWM na ENA przy zdjętej zworce ustawia wypełnienie, czyli prędkość.
3. Drugi kanał robi to samo na IN3, IN4 i ENB.

## Schemat podłączenia

![Uno i bateria do L298N](../images/l298n-motor-driver-wiring.svg)

Mapa z lekcji 4WD unika pinów zajętych przez inne rzeczy: D5 i D6 to PWM, D4 i D7 to lewy kierunek, D8 i D12 to prawy. Plus baterii na zacisk silnikowy. Masa baterii i masa Uno razem na GND modułu.

| Arduino Uno | L298N | Uwagi |
| --- | --- | --- |
| D5 | ENA | PWM, zworka zdjęta |
| D4 | IN1 | lewy kierunek |
| D7 | IN2 | lewy kierunek |
| D6 | ENB | PWM, zworka zdjęta |
| D8 | IN3 | prawy kierunek |
| D12 | IN4 | prawy kierunek |
| bateria + | +12V | zasilanie silników |
| GND | GND | Uno i bateria razem |

Okablowanie i schemat ideowy: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).

## Przykładowy kod

Kierunek to dwa `digitalWrite`, prędkość to `analogWrite` na pinie z tyldą. Biblioteka nie jest potrzebna.

```cpp
void setup() {
  pinMode(4, OUTPUT);
  pinMode(7, OUTPUT);
  pinMode(5, OUTPUT);
  digitalWrite(4, HIGH);
  digitalWrite(7, LOW);
  analogWrite(5, 180);
}

void loop() {}
```

Lewy silnik jedzie z umiarkowaną prędkością. Stoi przy założonej zworce ENA, bo PWM wtedy nie dochodzi. Kręci w złą stronę: zamień przewody na OUT1 i OUT2, nie mapę pinów.

## Ograniczenia i problemy

- Brak wspólnej masy z Uno daje losowe kierunki.
- Zworka 5 V przy zasilaniu 6 V z czterech AA bywa za słaba dla logiki. Wtedy 5 V podajesz z Uno i zdejmujesz zworkę.
- Radiator jest potrzebny, gdy moduł parzy. Dłuższy postój pod prądem zwartego silnika go dobija.

## Zastosowania

- Napęd dwóch silników TT.
- Lewa i prawa strona robota 4WD, po dwa silniki równolegle na kanał.

## Źródła

- Lekcja w tym repozytorium: [lekcja 29](/pl/components/29-l298n-tt-motors-and-shield/).
