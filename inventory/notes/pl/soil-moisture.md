# Czujnik wilgotności gleby

## Podstawowe informacje

- Nazwa: czujnik wilgotności gleby.
- Model: dwie elektrody na widelcu plus, często, płytka z AO i DO. Zestaw nie rozstrzyga, czy widelec jest rezystancyjny.
- Typ: sensor.
- Zastosowanie: próg „ziemia sucha / mokra” do podlewania.
- Zasada działania: mokra ziemia przewodzi między elektrodami lepiej niż sucha. AO to napięcie tego dzielnika. To nie jest procent wilgotności z laboratorium.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V na czas pomiaru |
| Interfejs | AO analogowe, DO progowe jeśli jest potencjometr |
| Jednostka | surowy ADC albo próg, nie % objętości |

## Budowa i pinout

![Wilgotność gleby: VCC, AO, DO, GND](../images/soil-moisture-pinout.svg)

Widelec idzie w ziemię. Płytka z elektroniką zostaje nad doniczką. Na płytce: VCC, GND, AO, czasem DO. Na samym widelcu bywają tylko dwa przewody i wtedy AO jest na module.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | zasilanie z GPIO, na chwilę |
| AO | napis AO | wilgotność jako napięcie |
| DO | napis DO, jeśli jest | próg z potencjometru |
| GND | napis GND | masa |

## Zasada działania, krok po kroku

1. Włączasz zasilanie elektrod na kilka milisekund.
2. Ziemia między nimi zamyka dzielnik tym mocniej, im jest wilgotniejsza.
3. Czytasz AO i wyłączasz zasilanie.

## Schemat podłączenia

![Uno: D7 zasila widelec, A0 czyta AO](../images/soil-moisture-wiring.svg)

Tak jak przy czujniku wody: VCC z D7, AO na A0, masa wspólna.

| Arduino Uno | Czujnik wilgotności gleby | Uwagi |
| --- | --- | --- |
| D7, wyjście | VCC | HIGH na 10 ms |
| GND | GND | wspólna masa |
| A0 | AO | odczyt |

Okablowanie i schemat ideowy: [lekcja 23](/pl/components/23-water-soil-and-pir-sensors/).

## Przykładowy kod

Interfejs analogowy, bez biblioteki. Próg 500 ustaw po pierwszym pomiarze suchej i mokrej ziemi.

```cpp
constexpr uint8_t PIN_PWR = 7;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_PWR, OUTPUT);
}

void loop() {
  digitalWrite(PIN_PWR, HIGH);
  delay(10);
  int raw = analogRead(A0);
  digitalWrite(PIN_PWR, LOW);
  Serial.println(raw < 500 ? "wet" : "dry");
  delay(2000);
}
```

Kierunek bywa odwrotny między płytkami: na jednej mokro to mały ADC, na innej duży. Wypisz liczbę w suchej i w podlanej ziemi i ustaw nierówność pod swój egzemplarz. `wet` nie oznacza konkretnego procentu.

## Ograniczenia i problemy

- Stałe napięcie na elektrodach rozpuszcza metal i zmienia odczyt z tygodnia na tydzień.
- Nawóz i sól w ziemi zawyżają przewodzenie.
- Widelec wbity płytko mierzy powierzchnię, nie korzenie.

## Zastosowania

- Przypomnienie o podlaniu.
- Próg do pompki, z osobnym sterowaniem pompą, nie z tego pinu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 23](/pl/components/23-water-soil-and-pir-sensors/).
