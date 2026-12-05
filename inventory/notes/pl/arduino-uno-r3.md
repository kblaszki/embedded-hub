# Arduino Uno R3

## Podstawowe informacje

- Nazwa: płytka z mikrokontrolerem ATmega328P.
- Model: zgodna z Arduino Uno R3. W zestawie jest klon.
- Typ: płytka sterująca.
- Zastosowanie: wszystkie szkice z tych notatek, które mówią o pinach D i A.
- Zasada działania: program w pamięci flash ustawia piny jako wejścia albo wyjścia 5 V. ADC mierzy 0–5 V w 1024 krokach. Pin 5 V jest wyjściem stabilizatora, nie wejściem.
- Producent: klon zgodny z Uno. Zestaw nie podaje jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Logika | 5 V |
| Pin 5V | wyjście, do około 400 mA z USB, mniej gdy gorący stabilizator |
| Pin 3.3V | wyjście małego prądu, około 50–150 mA. Wystarczy dla RC522, nie dla silnika |
| VIN / DC | 7–12 V na wejście stabilizatora. Koszyk 4×AA ma za mało |
| ADC | A0–A5, 10 bitów, odniesienie 5 V |
| PWM | piny z tyldą: 3, 5, 6, 9, 10, 11 |
| I2C | A4 SDA, A5 SCL |
| SPI | 11 MOSI, 12 MISO, 13 SCK |
| Przerwania | D2 i D3 |

## Budowa i pinout

![Uno: 5 V, masa, piny D i A](../images/arduino-uno-r3-pinout.svg)

Złącze USB i gniazdo DC są na jednej krawędzi. Piny cyfrowe 0–13 na drugiej dłuższej krawędzi, analogowe i zasilanie naprzeciw. D0 i D1 są też linią szeregową do USB. Nie wieszaj na nich czujnika, gdy używasz Serial.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| 5V | złącze zasilania | wyjście 5 V |
| 3.3V | obok 5V | wyjście 3,3 V |
| GND | kilka pinów | masa |
| VIN | obok masy | wejście 7–12 V |
| D0 D1 | przy USB | RX TX, zostaw wolne przy Serial |
| D2 D3 | cyfrowe | przerwania |
| A4 A5 | analogowe | I2C albo ADC |

## Zasada działania, krok po kroku

1. USB zasila płytkę i wgrywa szkic.
2. `pinMode` ustawia kierunek.
3. `digitalWrite` i `digitalRead` pracują na 5 V.
4. `analogRead` zwraca 0–1023 dla 0–5 V.

## Schemat podłączenia

![USB albo VIN](../images/arduino-uno-r3-wiring.svg)

Do pierwszych prób wystarcza USB. Silniki i serwa pod obciążeniem dostają osobne zasilanie i wspólną masę.

| Zasilanie | Uno | Uwagi |
| --- | --- | --- |
| USB | gniazdo | zasilanie biurkowe i program |
| VIN | 7–12 V | gdy USB nie starcza, nie jednocześnie z podejrzanym zasilaczem |

Okablowanie i schemat ideowy: [lekcja 02](/pl/components/02-digital-output-blink/), [lekcja 04](/pl/components/04-power-boards-and-buck/).

## Przykładowy kod

Dioda na płytce przy D13 mruga bez elementów. To najkrótszy test, że klon żyje.

```cpp
void setup() { pinMode(LED_BUILTIN, OUTPUT); }

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);
  delay(200);
  digitalWrite(LED_BUILTIN, LOW);
  delay(200);
}
```

Dioda przy D13 mruga. Nie mruga, a port jest widoczny: zły rodzaj płytki w IDE. Portu nie ma: kabel tylko do ładowania albo brak uprawnień do portu szeregowego.

## Ograniczenia i problemy

- Pin GPIO nie zasila silnika.
- 5 V na pin jest za wysokie dla gołego ESP32 i dla RC522.
- Koszyk 4×AA na VIN resetuje płytkę, bo stabilizator potrzebuje zapasu nad 5 V.
- D0 i D1 zajęte przez czujnik blokują wgrywanie.

## Zastosowania

- Płytka do wszystkich lekcji na 5 V.

## Źródła

- Lekcja w tym repozytorium: [lekcja 02](/pl/components/02-digital-output-blink/).
- Lekcja w tym repozytorium: [lekcja 04](/pl/components/04-power-boards-and-buck/).
