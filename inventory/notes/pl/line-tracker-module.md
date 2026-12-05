# Czujnik linii IR

## Podstawowe informacje

- Nazwa: czujnik odbicia do linii.
- Model: pojedyncza płytka IR z zestawu 4WD. W robocie są trzy: lewy, środek, prawy.
- Typ: sensor.
- Zastosowanie: odróżnienie ciemnej linii od jasnej podłogi.
- Zasada działania: dioda IR świeci w podłogę, odbiornik mierzy odbicie. Ciemna taśma odbija mniej niż jasna płyta. Potencjometr ustawia próg. To nie jest obraz kamery.
- Producent: moduł z zestawu 4WD, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Interfejs | DO cyfrowe. Część płytek ma też AO |
| Wysokość nad podłogą | kilka milimetrów. Za wysoko odbicie znika |
| Liczba w zestawie | 3 osobne płytki |

## Budowa i pinout

![Czujnik linii: VCC, OUT, GND](../images/line-tracker-module-pinout.svg)

Mała płytka, dwie diody skierowane w dół, gdy jest zamontowana pod robotem. Piny VCC, GND i OUT. Potencjometr kalibrujesz na tej podłodze, po której robot jeździ, nie na biurku obok.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | zasilanie 5 V |
| OUT | napis OUT albo DO | linia albo podłoga |
| GND | napis GND | masa |

## Zasada działania, krok po kroku

1. Dioda świeci w powierzchnię kilka milimetrów niżej.
2. Jasna podłoga odbija więcej niż czarna taśma.
3. Komparator zamienia to na jeden bit.
4. Trzy bity obok siebie mówią, czy linia jest pod lewym, środkowym czy prawym czujnikiem.

## Schemat podłączenia

![Uno: D2 do OUT](../images/line-tracker-module-wiring.svg)

Jeden czujnik: OUT na D2. Trzy czujniki dostają trzy piny, na przykład D2, D3 i D4. Wspólne VCC i GND.

| Arduino Uno | Czujnik linii IR | Uwagi |
| --- | --- | --- |
| 5V | VCC | wspólne dla trzech |
| GND | GND | wspólna masa |
| D2 | OUT | jeden czujnik. Kolejne na D3 i D4 |

Okablowanie i schemat ideowy: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).

## Przykładowy kod

Jeden bit na czujnik. Biblioteka nie jest potrzebna.

```cpp
constexpr uint8_t PIN_L = 2;
constexpr uint8_t PIN_C = 3;
constexpr uint8_t PIN_R = 4;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_L, INPUT);
  pinMode(PIN_C, INPUT);
  pinMode(PIN_R, INPUT);
}

void loop() {
  Serial.print(digitalRead(PIN_L) == LOW ? "L" : "-");
  Serial.print(digitalRead(PIN_C) == LOW ? "C" : "-");
  Serial.println(digitalRead(PIN_R) == LOW ? "R" : "-");
  delay(50);
}
```

`-C-` oznacza, że linia jest pod środkiem, jeśli LOW to czerń na twojej płytce. Jeśli litery świecą na białej podłodze, odwróć warunek. Kalibracja potencjometrem ma dać same myślniki na podłodze i literę na taśmie.

## Ograniczenia i problemy

- Wysokość i rodzaj podłogi zmieniają próg. Potencjometr z biurka nie pasuje do paneli.
- Błyszcząca taśma i słońce oszukują odbiornik.
- Rozstaw trzech płytek szerszy niż linia gubi zakręty.

## Zastosowania

- Robot jadący po czarnej taśmie.
- Wykrycie krawędzi stołu, gdy podłoga nagle znika.

## Źródła

- Lekcja w tym repozytorium: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).
