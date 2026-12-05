# Czujnik szczelinowy

## Podstawowe informacje

- Nazwa: optyczna bramka szczelinowa.
- Model: moduł z nadajnikiem i odbiornikiem po dwóch stronach szczeliny.
- Typ: sensor.
- Zastosowanie: zliczanie zębów tarczy, krańcówka, wykrycie, że coś weszło w szczelinę.
- Zasada działania: wiązka IR leci przez szczelinę. Przedmiot w szczelinie ją przerywa i DO zmienia stan. To nie patrzy na odległość przed robotem.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Interfejs | cyfrowy DO |
| Szczelina | szerokość rzędu kilku milimetrów, pod tarczę albo kartonik |

## Budowa i pinout

![Szczelina: VCC, DO, GND](../images/optical-break-pinout.svg)

Widły z szczeliną pośrodku. Piny VCC, GND i DO są na laminacie obok. Nic nie przykładaj do diod od frontu. Przedmiot ma wejść w szczelinę.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | zasilanie 5 V |
| DO | napis DO albo OUT | wiązka cała albo przerwana |
| GND | napis GND | masa |

## Zasada działania, krok po kroku

1. Nadajnik świeci przez szczelinę na odbiornik.
2. Pusta szczelina trzyma jeden stan DO.
3. Kartonik, ząb tarczy albo palec w szczelinie przełącza DO.

## Schemat podłączenia

![Uno: D2 do DO](../images/optical-break-wiring.svg)

DO na D2. Przy tarczy enkoderowej zęby muszą wchodzić w szczelinę, nie przejeżdżać obok.

| Arduino Uno | Czujnik szczelinowy | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | DO | wiązka |

Okablowanie i schemat ideowy: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).

## Przykładowy kod

Do zliczania zębów łap zbocze, nie poziom w pętli z długim `delay`.

```cpp
constexpr uint8_t PIN_DO = 2;
volatile uint16_t teeth = 0;

void onTooth() { teeth++; }

void setup() {
  Serial.begin(9600);
  pinMode(PIN_DO, INPUT);
  attachInterrupt(digitalPinToInterrupt(PIN_DO), onTooth, FALLING);
}

void loop() {
  Serial.println(teeth);
  delay(200);
}
```

Licznik rośnie, gdy ząb przetnie wiązkę zboczem opadającym. Jeśli stoi w miejscu, odwróć zbocze na `RISING` albo sprawdź, czy tarcza naprawdę wchodzi w szczelinę.

## Ograniczenia i problemy

- Przezroczyste tworzywo często nie przerywa wiązki.
- Pył w szczelinie wygląda jak stała przeszkoda.
- Szybka tarcza i `delay` w pętli gubią zęby, jeśli nie używasz przerwania.

## Zastosowania

- Licznik obrotów z tarczą `encoder-disc-tt`.
- Krańcówka: chorągiewka wchodzi w szczelinę.

## Źródła

- Lekcja w tym repozytorium: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).
