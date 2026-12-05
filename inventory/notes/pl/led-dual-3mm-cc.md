# LED dwukolorowa 3 mm

## Podstawowe informacje

- Nazwa: dioda dwukolorowa 3 mm, wspólna katoda.
- Model: moduł albo dioda z zestawu, dwie barwy i wspólna katoda.
- Typ: dioda.
- Zastosowanie: dwa stany, na przykład zajęte i wolne, bez trzeciego koloru.
- Zasada działania: dwie diody, jedna katoda. Zapalasz jedną albo drugą. Obie naraz dają mieszankę, jeśli obie barwy są w tej soczewce.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Wspólna | katoda do GND |
| Rezystor | 220 Ω na każdą barwę |
| Rozmiar | 3 mm, mniejszy prąd niż duża dioda przy tym samym wrażeniu jasności |

## Budowa i pinout

![Dwukolorowa: dwie anody i katoda](../images/led-dual-3mm-cc-pinout.svg)

Trzy wyprowadzenia. Środkowe albo oznaczone minusem to katoda. Dwa skrajne to dwie barwy.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| C1 | pierwsza barwa | przez 220 Ω |
| COM | środkowa albo minus | katoda do GND |
| C2 | druga barwa | przez 220 Ω |

## Zasada działania, krok po kroku

1. Katoda na masie.
2. HIGH na jednym kanale zapala jedną barwę.
3. Drugi kanał zostaje LOW.

## Schemat podłączenia

![D8 i D9](../images/led-dual-3mm-cc-wiring.svg)

D8 i D9 przez rezystory, wspólna na GND.

| Arduino Uno | LED dwukolorowa 3 mm | Uwagi |
| --- | --- | --- |
| D8 | C1 | 220 Ω |
| D9 | C2 | 220 Ω |
| GND | COM | katoda |

Okablowanie i schemat ideowy: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).

## Przykładowy kod

Dwa wyjścia.

```cpp
void setup() {
  pinMode(8, OUTPUT);
  pinMode(9, OUTPUT);
}

void loop() {
  digitalWrite(8, HIGH);
  digitalWrite(9, LOW);
  delay(400);
  digitalWrite(8, LOW);
  digitalWrite(9, HIGH);
  delay(400);
}
```

Dwie barwy na przemian. Obie naraz przy jednym HIGH: wspólna nóżka nie jest katodą albo kanały są zwarte. Ciemno: katoda nie na masie.

## Ograniczenia i problemy

- 3 mm przy prądzie dużej diody żyje krócej. 220 Ω przy 5 V jest górną okolicą.
- Wspólna anoda z tym szkicem nie świeci.

## Zastosowania

- Dwa stany jednym punktem świetlnym.

## Źródła

- Lekcja w tym repozytorium: [lekcja 13](/pl/components/13-rgb-and-dual-color-leds/).
