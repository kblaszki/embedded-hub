# Termistor NTC 10 kΩ

## Podstawowe informacje

- Nazwa: termistor NTC.
- Model: 10 kΩ przy 25 °C. Beta w zestawach jest zwykle około 3950. Dokładną wartość ma karta elementu, której zestaw nie dokłada.
- Typ: sensor, element pasywny.
- Zastosowanie: pomiar temperatury przez dzielnik napięcia.
- Zasada działania: rezystancja maleje, gdy temperatura rośnie. Sam termistor nie wytwarza napięcia. Napięcie powstaje w dzielniku z rezystorem 10 kΩ.
- Producent: element z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Rezystancja | 10 kΩ przy 25 °C |
| Beta | przyjmij około 3950, jeśli obudowa jej nie podaje |
| Polaryzacja | brak. Nóżki są zamienne |
| Interfejs | dzielnik rezystancyjny, odczyt analogowy |
| Zakres praktyczny | okolice temperatury pokojowej. Daleko od 25 °C błąd Bety rośnie |

## Budowa i pinout

![Termistor NTC: dwie nóżki bez polaryzacji](../images/thermistor-10k-pinout.svg)

Dwie nóżki, bez plusa i minusa. Jedna idzie do 5 V, druga do węzła z rezystorem 10 kΩ. Drugi koniec rezystora idzie do masy. Węzeł idzie na A0.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| A | dowolna nóżka | do 5 V |
| B | druga nóżka | węzeł dzielnika, do A0 i do rezystora 10 kΩ |

## Zasada działania, krok po kroku

1. Składasz dzielnik: 5 V, termistor, węzeł, rezystor 10 kΩ, masa.
2. Gdy robi się cieplej, termistor ma mniej omów i napięcie węzła spada.
3. Z napięcia liczysz rezystancję, a z rezystancji temperaturę równaniem Bety.

## Wzory

Przy rezystorze stałym 10 kΩ na dole dzielnika:

`r = 10000.0 * adc / (1023.0 - adc)`

`tempC = 1.0 / (1.0 / (25.0 + 273.15) + log(r / 10000.0) / 3950.0) - 273.15`

Gdy `adc` jest 0 albo 1023, dzielnik jest zwarty albo rozwarty i wzoru nie liczysz.

## Schemat podłączenia

![Dzielnik NTC 10 kΩ na A0](../images/thermistor-10k-wiring.svg)

Termistor jest między 5 V a A0. Rezystor 10 kΩ jest między A0 a GND.

| Arduino Uno | Termistor NTC 10 kΩ | Uwagi |
| --- | --- | --- |
| 5V | nóżka A | góra dzielnika |
| A0 | nóżka B | węzeł |
| GND | rezystor 10 kΩ | dół dzielnika, drugi koniec rezystora na węźle |

Okablowanie i schemat ideowy: [lekcja 22](/pl/components/22-temperature-and-humidity-sensors/).

## Przykładowy kod

Interfejs to `analogRead`. Biblioteka nie jest potrzebna. Beta 3950 jest przybliżeniem, dopóki nie zmierzysz elementu.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  int adc = analogRead(A0);
  if (adc <= 0 || adc >= 1023) {
    Serial.println("open");
    delay(500);
    return;
  }
  float r = 10000.0f * adc / (1023.0f - adc);
  float inv = (1.0f / (25.0f + 273.15f)) + log(r / 10000.0f) / 3950.0f;
  float tempC = (1.0f / inv) - 273.15f;
  Serial.println(tempC, 1);
  delay(500);
}
```

Wydruk jest w stopniach. W pokoju, przy Becie 3950, oczekuj okolicy 20–30. Duży błąd stały zwykle oznacza inną Betę, nie zły pin.

## Ograniczenia i problemy

- Zależność jest nieliniowa. Ten sam krok ADC znaczy co innego przy 0 °C i przy 40 °C.
- Prąd dzielnika lekko grzeje termistor. Przy 5 V i 10 kΩ to ułamek stopnia.
- Zwarcie nóżek daje skrajny odczyt ADC i fałszywą temperaturę, jeśli nie odrzucisz 0 i 1023.

## Zastosowania

- Termometr, gdy nie masz DS18B20 ani DHT.
- Próg analogowy do włączenia wentylatora.

## Źródła

- Lekcja w tym repozytorium: [lekcja 22](/pl/components/22-temperature-and-humidity-sensors/).
