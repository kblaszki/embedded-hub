# Joystick XY

## Podstawowe informacje

- Nazwa: joystick analogowy z przyciskiem.
- Model: moduł klasy KY-023, dwa potencjometry 10 kΩ i styk pod drążkiem.
- Typ: wejście.
- Zastosowanie: sterowanie robotem, serwem, menu.
- Zasada działania: przechylenie kręci dwoma potencjometrami. Wciśnięcie zwiera SW do masy. Moduł nie wysyła współrzędnych, tylko dwa napięcia i styk.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Pobór prądu | około 1 mA |
| Osie | 0–5 V, w spoczynku około 2,5 V |
| ADC na Uno | 0–1023, spoczynek zwykle 495–530 |
| Przycisk | active-LOW, potrzebuje `INPUT_PULLUP` |
| Martwa strefa | około ±45 jednostek wokół 512 |

## Budowa i pinout

![Joystick: GND, +5V, VRx, VRy, SW](../images/joystick-xy-pinout.svg)

Piny stoją w rzędzie przy krawędzi i są podpisane: GND, +5V, VRx, VRy, SW. Oś, która rusza się w lewo i w prawo, to zwykle VRx, ale na taniej płytce zdarza się odwrotnie. Sprawdź to jednym ruchem.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| +5V | napis +5V | zasilanie potencjometrów |
| GND | napis GND | masa |
| VRx | napis VRx | jedna oś, do A0 |
| VRy | napis VRy | druga oś, do A1 |
| SW | napis SW | styk do masy po wciśnięciu |

## Zasada działania, krok po kroku

1. Każdy potencjometr jest dzielnikiem między 5 V a masą.
2. Drążek przesuwa ślizgacz i zmienia napięcie VRx albo VRy.
3. Sprężyna wraca w okolice środka, rzadko dokładnie w 512.
4. Wciśnięcie drążka zwiera SW do GND.

## Wzory

Z odczytu robisz wychylenie od −1 do 1, z martwą strefą:

`delta = analogRead(pin) - 512`

`axis = abs(delta) < 45 ? 0 : delta / 512.0`

Bez martwej strefy silnik albo serwo pełza, choć drążek leży.

## Schemat podłączenia

![Uno: A0, A1 i D2](../images/joystick-xy-wiring.svg)

VRx na A0, VRy na A1, SW na D2 z pull-upem.

| Arduino Uno | Joystick XY | Uwagi |
| --- | --- | --- |
| 5V | +5V | zasilanie |
| GND | GND | wspólna masa |
| A0 | VRx | oś |
| A1 | VRy | oś |
| D2 | SW | `INPUT_PULLUP` |

Okablowanie i schemat ideowy: [lekcja 07](/pl/components/07-joystick-xy-and-ps2-pad/).

## Przykładowy kod

Dwa `analogRead` i jeden pin cyfrowy. Biblioteka nie jest potrzebna.

```cpp
constexpr uint8_t PIN_SW = 2;

float axis(int pin) {
  int delta = analogRead(pin) - 512;
  if (abs(delta) < 45) return 0.0f;
  return delta / 512.0f;
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_SW, INPUT_PULLUP);
}

void loop() {
  Serial.print(axis(A0), 2);
  Serial.print(" ");
  Serial.print(axis(A1), 2);
  Serial.print(" ");
  Serial.println(digitalRead(PIN_SW) == LOW ? "click" : "-");
  delay(50);
}
```

Dwie pierwsze liczby to osie od około −1 do 1. Zero w spoczynku jest zamierzone. `click` oznacza wciśnięty drążek. Jeśli lewo-prawo rusza drugą liczbę, zamień A0 z A1 w opisie, nie w mechanice.

## Ograniczenia i problemy

- Środek mechaniczny nie jest 512. Bez martwej strefy napęd nie stoi.
- Na ESP32 napięcie 5 V z VRx jest za wysokie. Zasil joystick z 3,3 V, wtedy cała skala mieści się w ADC.
- SW bez pull-upu pływa i losowo klika.

## Zastosowania

- Jazda robotem.
- Ustawianie serwa.
- Poruszanie kursorem po menu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 07](/pl/components/07-joystick-xy-and-ps2-pad/).
