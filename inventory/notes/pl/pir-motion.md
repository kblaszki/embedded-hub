# PIR HC-SR501

## Podstawowe informacje

- Nazwa: pasywny czujnik ruchu.
- Model: moduł klasy HC-SR501, kopułka Fresnela na wierzchu.
- Typ: sensor.
- Zastosowanie: wykrycie, że ktoś przeszedł, alarm, światło na ruch.
- Zasada działania: czujnik nie mierzy odległości. Widzi zmianę promieniowania cieplnego między dwoma polami. Człowiek, który idzie, przełącza OUT na HIGH. Człowiek, który stoi, znika.
- Producent: moduł zgodny z HC-SR501. Zestaw nie podaje jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5–20 V typowo. Na Uno bierz 5 V |
| Pobór prądu | typowo poniżej 1 mA poza chwilą załączenia |
| Wyjście | HIGH około 3,3 V, gdy widzi ruch |
| Czas HIGH | potencjometr Tx, od ułamka sekundy do kilku minut |
| Czułość | potencjometr Sx, zasięg rzędu kilku metrów |
| Rozgrzewanie | 30–60 s po podaniu zasilania, w tym czasie OUT bywa losowy |

## Budowa i pinout

![PIR: VCC, OUT, GND](../images/pir-motion-pinout.svg)

Pod kopułką, na dole płytki, są trzy piny. Patrząc na nadruk, zwykle VCC, OUT, GND. Dwa potencjometry siedzą na odwrocie: jeden czas, drugi czułość. Zworka H / L, jeśli jest, wybiera powtarzanie impulsu albo pojedyncze załączenie.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | skrajny, napis VCC | zasilanie 5 V |
| OUT | środkowy | HIGH 3,3 V przy ruchu |
| GND | skrajny, napis GND | masa |

OUT jest na 3,3 V, więc na Uno wchodzi wprost. Na ESP32 też jest bezpieczny. Nie myl go z ECHO z HC-SR04, które jest na 5 V.

## Zasada działania, krok po kroku

1. Po zasileniu moduł przez pół minuty się ustala. Ignoruj OUT w tym czasie.
2. Soczewka dzieli pole widzenia na sektory.
3. Przejście ciepłego obiektu między sektorami podnosi OUT.
4. OUT zostaje HIGH przez czas ustawiony potencjometrem, nawet gdy ruch już ustał.

## Schemat podłączenia

![Uno: D2 do OUT](../images/pir-motion-wiring.svg)

VCC z 5 V, OUT na D2 jako zwykłe wejście, bez pull-upu, bo moduł sam trzyma poziom.

| Arduino Uno | PIR HC-SR501 | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie stałe, nie z pinu GPIO |
| GND | GND | wspólna masa |
| D2, INPUT | OUT | HIGH = ruch |

Okablowanie i schemat ideowy: [lekcja 23](/pl/components/23-water-soil-and-pir-sensors/).

## Przykładowy kod

Interfejs to jeden pin cyfrowy. Biblioteka nie jest potrzebna.

```cpp
constexpr uint8_t PIN_PIR = 2;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_PIR, INPUT);
  delay(40000);
}

void loop() {
  Serial.println(digitalRead(PIN_PIR) == HIGH ? "motion" : "still");
  delay(100);
}
```

`motion` oznacza HIGH. Tuż po starcie, zanim minie `delay` w `setup`, ten napis nic nie znaczy. Osoba stojąca bez ruchu wraca do `still`, gdy skończy się czas Tx.

## Ograniczenia i problemy

- Szkło, gruba zasłona i obiekt o temperaturze tła są słabo widoczne.
- Nawiew, słońce na soczewkę i grzejnik dają fałszywe alarmy.
- Nie mierzy odległości ani liczby osób.
- Potencjometr czasu ustawiony na minuty wygląda jak zacięty HIGH.

## Zastosowania

- Światło włączane przejściem.
- Alarm obecności.

## Źródła

- Lekcja w tym repozytorium: [lekcja 23](/pl/components/23-water-soil-and-pir-sensors/).
