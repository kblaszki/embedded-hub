# HC-SR04

## Podstawowe informacje

- Nazwa: ultradźwiękowy czujnik odległości.
- Model: HC-SR04 (i zgodne z nim płytki z zestawów).
- Typ: sensor.
- Zastosowanie: odległość do przeszkody w robocie, alarm zbliżeniowy, prosty pomiar poziomu.
- Producent: moduł zgodny z HC-SR04; zestawy nie podają jednej marki.

## Zasada działania

Moduł nie podaje centymetrów. Wysyła paczkę dźwięku i mierzy, po jakim czasie wraca echo.

1. Mikrokontroler ustawia TRIG na LOW na kilka mikrosekund, potem HIGH na 10 µs i z powrotem na LOW.
2. Moduł wysyła 8 impulsów 40 kHz.
3. Fala odbija się od przeszkody.
4. Moduł trzyma ECHO w HIGH, aż echo wróci.
5. Czas tego impulsu to lot tam i z powrotem.
6. Odległość liczysz z tego czasu. Między pomiarami czekaj co najmniej 60 ms.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V, nie z pinu GPIO |
| Pobór prądu | typowo około 15 mA w trakcie pomiaru |
| Częstotliwość | 40 kHz, 8 impulsów na pomiar |
| Zakres | około 2–400 cm (poniżej 2 cm odczyt jest niewiarygodny) |
| Kąt | typowo około 15° |
| Interfejs | cyfrowy, TRIG / ECHO |
| Minimalna przerwa | 60 ms |

## Budowa i pinout

Dwa okrągłe przetworniki są z przodu, cztery piny w rzędzie na dolnej krawędzi. Nazwy są nadrukowane obok pinów. Gdy przetworniki są zwrócone do ciebie, a piny w dół, od lewej jest VCC, TRIG, ECHO, GND.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | skrajny, napis VCC | zasilanie +5 V |
| TRIG | drugi | wejście; impuls HIGH około 10 µs startuje pomiar |
| ECHO | trzeci | wyjście 5 V; HIGH przez czas lotu tam i z powrotem |
| GND | skrajny naprzeciw VCC | masa wspólna z płytką |

Zamiana TRIG z ECHO daje zera albo odczyty bez sensu.

## Komunikacja i obsługa

- Interfejs: dwa piny GPIO, bez I2C, SPI i UART.
- Odczyt: `pulseIn(ECHO, HIGH, 30000UL)`. Timeout 30000 µs jest obowiązkowy. Bez niego `pulseIn` przy braku echa czeka pełną sekundę.
- Biblioteka nie jest wymagana. NewPing jest opcją, nie warunkiem.

## Schemat podłączenia

Na Uno ECHO wchodzi wprost na pin cyfrowy, bo Uno jest na 5 V. Na ESP32 ECHO jest za wysokie na logikę 3,3 V: 2 kΩ od ECHO do pinu i 1 kΩ z pinu do masy.

| Arduino Uno | HC-SR04 | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D10, wyjście | TRIG | impuls 10 µs |
| D11, wejście | ECHO | impuls 5 V |

Okablowanie i schemat ideowy: [lekcja 24](/pl/components/24-ultrasonic-hcsr04-and-pulse/).

## Programowanie

Dźwięk w 20°C leci około 0,0343 cm na mikrosekundę. Impuls ECHO obejmuje drogę tam i z powrotem, więc `cm = us * 0.0343 / 2`, czyli `cm = us / 58.2`. Gdy `pulseIn` zwróci 0, to brak echa, nie odległość zero.

```cpp
constexpr uint8_t TRIG_PIN = 10;
constexpr uint8_t ECHO_PIN = 11;

float readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);
  unsigned long us = pulseIn(ECHO_PIN, HIGH, 30000UL);
  if (us == 0) return -1.0f;
  return us / 58.2f;
}

void setup() {
  Serial.begin(9600);
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  Serial.println(readDistanceCm());
  delay(60);
}
```

## Ograniczenia i problemy

- Miękka albo porowata powierzchnia (zasłona, gąbka) pochłania dźwięk i echo nie wraca.
- Ściana pod skosem odbija falę obok czujnika.
- Drugi sonar w tym samym pomieszczeniu miesza echo.
- Prędkość dźwięku rośnie z temperaturą, więc ten sam czas daje trochę inną odległość.
- Zakres kończy się około 4 m. Timeout 30 ms i tak odcina dalsze echa.

## Zastosowania

- Robot omijający przeszkody.
- Alarm „coś jest bliżej niż 20 cm”.
- Prosty pomiar poziomu w zbiorniku.
- Drzwi otwierane zbliżeniem.

## Źródła

- Lekcja w tym repozytorium: [lekcja 24](/pl/components/24-ultrasonic-hcsr04-and-pulse/).
