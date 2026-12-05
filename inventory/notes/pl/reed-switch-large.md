# Duży kontaktron

## Podstawowe informacje

- Nazwa: kontaktron na większej płytce.
- Model: ten sam rodzaj styku co `reed-switch-mini`, na większym laminacie z zestawu.
- Typ: sensor.
- Zastosowanie: magnes przy drzwiach albo osłonie, gdy mała płytka jest za ciasna mechanicznie.
- Zasada działania: styki w szklanej rurce zwierają się w polu magnesu i puszczają, gdy magnes odjedzie.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie modułu | 5 V |
| Interfejs | cyfrowy DO |
| Różnica wobec mini | większa płytka i często dłuższa rurka, więc magnes łapiesz z nieco większej odległości |

## Budowa i pinout

![Duży kontaktron: VCC, DO, GND](../images/reed-switch-large-pinout.svg)

Większy laminat, rurka na środku, piny na krawędzi. Napisy VCC, GND, DO albo S.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC albo + | zasilanie |
| DO | napis DO albo S | stan styku |
| GND | napis GND albo − | masa |

## Zasada działania, krok po kroku

1. Magnes wzdłuż rurki zwier styki.
2. Moduł wystawia stan na DO.
3. Po odsunięciu magnesu styk wraca i DO wraca.

## Schemat podłączenia

![Uno: D2 do dużego kontaktronu](../images/reed-switch-large-wiring.svg)

Tak samo jak mini: DO na D2, masa wspólna.

| Arduino Uno | Duży kontaktron | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | DO | stan |

Okablowanie i schemat ideowy: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).

## Przykładowy kod

Ten sam szkic co przy małym kontaktronie.

```cpp
constexpr uint8_t PIN_DO = 2;

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT_PULLUP);
}

void loop() {
  Serial.println(digitalRead(PIN_DO) == LOW ? "magnet" : "open");
  delay(20);
}
```

`magnet` to LOW. Dłuższa rurka zwykle łapie magnes z odrobinę większej odległości niż mini.

## Ograniczenia i problemy

- Większa płytka łatwiej pęka na złączu rurki, gdy gniecie się ją w obudowie.
- Drgania styku są te same co w małej rurce.
- Nie puszczaj przez styk prądu silnika.

## Zastosowania

- Czujnik drzwi, gdy mini jest za mały do uchwytu.
- Osłona bezpieczeństwa na magnes.

## Źródła

- Lekcja w tym repozytorium: [lekcja 11](/pl/components/11-magnetic-hall-and-reed-sensors/).
