# Czujnik dotyku

## Podstawowe informacje

- Nazwa: pojemnościowy czujnik dotyku.
- Model: mała płytka z polem metalowym albo oczkiem na przewód.
- Typ: sensor.
- Zastosowanie: przycisk bez styku mechanicznego, dotknięcie obudowy.
- Zasada działania: palec zwiększa pojemność pola. Układ na płytce przełącza DO. Nie trzeba zdejmować ładunku ani domykać obwodu do masy.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V na typowej płytce zestawu. Część układów TTP223 znosi 2,5–5,5 V |
| Interfejs | cyfrowy DO |
| Pobór | poniżej 1 mA w spoczynku, typowo |

## Budowa i pinout

![Dotyk: VCC, DO, GND](../images/touch-metal-pinout.svg)

Trzy piny: VCC, GND, DO albo S. Pole dotykowe jest po drugiej stronie płytki albo jako oczko. Długi przewód do oczka działa jak większa antena i bywa za czuły.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | zasilanie |
| DO | napis S albo DO | stan dotknięcia |
| GND | napis GND | masa |

## Zasada działania, krok po kroku

1. W spoczynku pojemność pola jest mała i DO trzyma stan jałowy.
2. Palec przy polu zwiększa pojemność.
3. Układ przełącza DO na czas dotknięcia albo zatrzaskuje je, jeśli płytka jest w trybie toggle. Tryb bywa wybrany zworką albo ścieżką.

## Schemat podłączenia

![Uno: D2 do DO](../images/touch-metal-wiring.svg)

DO na D2. Dotykasz pola, nie pinu sygnałowego.

| Arduino Uno | Czujnik dotyku | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| D2 | DO | stan |

Okablowanie i schemat ideowy: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).

## Przykładowy kod

Zwykły odczyt cyfrowy. Biblioteka nie jest potrzebna.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT);
}

void loop() {
  Serial.println(digitalRead(2) == HIGH ? "touch" : "idle");
  delay(50);
}
```

Na części płytek dotyk to HIGH, na części LOW. Jeśli napis nie zgadza się z palcem, odwróć warunek. Gdy stan zostaje po oderwaniu palca, płytka jest w trybie zatrzasku.

## Ograniczenia i problemy

- Gruba rękawiczka i bardzo sucha skóra osłabiają reakcję.
- Długi przewód do pola łapie zbliżenie z kilku centymetrów.
- Brak wspólnej masy z zasilaniem, które trzymasz w drugiej ręce, bywa niestabilny. Masa układu i tak musi być wspólna z płytką.

## Zastosowania

- Przycisk pod obudową.
- Włącznik lampki jednym dotknięciem.

## Źródła

- Lekcja w tym repozytorium: [lekcja 12](/pl/components/12-touch-and-optical-ir-sensors/).
