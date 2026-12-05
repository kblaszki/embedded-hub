# HC-SR04

Kopia testowa. Katalog ładuje [ultrasonic-hcsr04.md](../../../inventory/notes/pl/ultrasonic-hcsr04.md). Tu podłączenie jest rysunkiem ze skillu circuit-diagram-generator. Pinout i wykres czasu zostają ręcznymi SVG.

## Podstawowe informacje

- Nazwa: ultradźwiękowy czujnik odległości.
- Model: HC-SR04 (i zgodne z nim płytki z zestawów).
- Typ: sensor.
- Zastosowanie: odległość do przeszkody w robocie, alarm zbliżeniowy, prosty pomiar poziomu.
- Zasada działania: moduł nie podaje centymetrów. Wysyła paczkę dźwięku i mierzy, po jakim czasie wraca echo.
- Producent: moduł zgodny z HC-SR04; zestawy nie podają jednej marki.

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

![Pinout HC-SR04: VCC, TRIG, ECHO, GND](../../../inventory/notes/images/ultrasonic-hcsr04-pinout.svg)

Dwa okrągłe przetworniki są z przodu, cztery piny w rzędzie na dolnej krawędzi. Nazwy są nadrukowane obok pinów. Gdy przetworniki są zwrócone do ciebie, a piny w dół, od lewej jest VCC, TRIG, ECHO, GND. Na płytce lewy przetwornik bywa opisany T, a prawy R.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | skrajny, napis VCC | zasilanie +5 V |
| TRIG | drugi | wejście; impuls HIGH około 10 µs startuje pomiar |
| ECHO | trzeci | wyjście 5 V; HIGH przez czas lotu tam i z powrotem |
| GND | skrajny naprzeciw VCC | masa wspólna z płytką |

Zamiana TRIG z ECHO daje zera albo odczyty bez sensu.

## Zasada działania, krok po kroku

![Impuls TRIG, paczka 40 kHz i czas ECHO](../../../inventory/notes/images/ultrasonic-hcsr04-timing.svg)

1. Mikrokontroler ustawia TRIG na LOW na kilka mikrosekund, potem HIGH na 10 µs i z powrotem na LOW.
2. Moduł wysyła 8 impulsów 40 kHz.
3. Fala odbija się od przeszkody.
4. Moduł trzyma ECHO w HIGH, aż echo wróci.
5. Czas tego impulsu to lot tam i z powrotem.
6. Odległość liczysz z tego czasu. Między pomiarami czekaj co najmniej 60 ms.

Odczyt to `pulseIn(ECHO, HIGH, 30000UL)`. Timeout 30000 µs jest obowiązkowy. Bez niego `pulseIn` przy braku echa czeka pełną sekundę.

## Wzory

Odległość to połowa drogi, którą dźwięk pokonuje tam i z powrotem: `d = t * v / 2`.

- `d` — odległość od przeszkody.
- `t` — czas impulsu ECHO.
- `v` — prędkość dźwięku, około 343 m/s w 20°C, czyli 0,0343 cm na mikrosekundę.

Stąd `cm = us * 0.0343 / 2`, czyli `cm = us / 58.2`. Zapis `us / 58` to zaokrąglenie tego samego wzoru. Ta notatka i kod używają 58.2. Gdy `pulseIn` zwróci 0, to brak echa, nie odległość zero.

## Schemat podłączenia

![Schemat podłączenia HC-SR04 do Arduino Uno: 5V do VCC, D10 do TRIG, D11 do ECHO i wspólna masa](../img/circuit-diagram.png)

Kolory: **czerwony** to zasilanie, **bursztynowy** to sygnały, **czarny** to masa. Kropka oznacza połączenie. Przewody, które się tylko krzyżują i nie mają kropki, nie są połączone.

- **5V** idzie do **VCC**.
- **GND** Uno i **GND** czujnika schodzą na dolną szynę.
- **D10**, wyjście, idzie do **TRIG**.
- **D11**, wejście, idzie do **ECHO**.

### Płytka stykowa

To nie jest przełącznik stylu. `schemdraw.pictorial` dokłada płytkę i elementy w rastrze 0,1 cala. Gotowego HC-SR04 ani Uno w bibliotece nie ma, więc oba są dorysowane w tej skali.

![HC-SR04 na płytce stykowej: piny w kolumnie E, wiersze 14–17, 5V i GND na lewej szynie, D10 do TRIG, D11 do ECHO](../img/pictorial-diagram.png)

Cztery piny modułu wchodzą w kolumnę E, wiersze 14–17. W jednym wierszu otwory A–E są już połączone, więc piny nie mogą siedzieć obok siebie w jednym rzędzie. Czerwony mostek przy wierszu 14 przeskakuje nad szyną masy. Bursztynowy przewód z D10 dochodzi do TRIG (wiersz 15), z D11 do ECHO (wiersz 16).

Na Uno ECHO wchodzi wprost na pin cyfrowy, bo Uno jest na 5 V. Na ESP32 ECHO jest za wysokie na logikę 3,3 V: 2 kΩ od ECHO do pinu i 1 kΩ z pinu do masy. Dzielnika nie ma na rysunku.

| Arduino Uno | HC-SR04 | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D10, wyjście | TRIG | impuls 10 µs |
| D11, wejście | ECHO | impuls 5 V |

Okablowanie i schemat ideowy: [lekcja 24](/pl/components/24-ultrasonic-hcsr04-and-pulse/).

## Przykładowy kod

Interfejs to dwa piny GPIO, bez I2C, SPI i UART. Biblioteka nie jest wymagana. NewPing jest opcją, nie warunkiem.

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
