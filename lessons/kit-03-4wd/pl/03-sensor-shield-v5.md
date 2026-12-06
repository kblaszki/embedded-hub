# Lekcja 03 — Nakładka, te same sygnały

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/03-sensor-shield-v5.md)

## Cel

Nałożyć Sensor Shield V5 i przenieść cztery przewody kierunku oraz masę na złącza `G` `V` `S`. Szkic z lekcji 02 zostaje. Zworki `ENA` i `ENB` też.

## Kryteria sukcesu

- [ ] Nakładka siedzi równo. Żaden pin Uno nie wystaje obok niej.
- [ ] Ten sam szkic kręci kołami tak jak w lekcji 02.
- [ ] Niebieski zacisk jest pusty. Żaden przewód mostka nie siedzi w `V`.

## Części

| Ilość | Część | id |
| --- | --- | --- |
| 1 | Nakładka | `sensor-shield-v5` |
| 1 | Uno z lekcji 02 | `arduino-uno-r3` |
| 1 | Mostek już podłączony do silników i koszyka | `l298n-motor-driver` |

Notatka: [Sensor Shield V5](../../../inventory/notes/pl/sensor-shield-v5.md).

## Podstawowe informacje

Nakładka nie liczy i nie ma adresu. `D7` na nakładce to ten sam `D7` co na Uno. Przy każdym numerze są trzy piny: `G` masa, `V` 5 V, `S` sygnał. Kolejność sprawdź na nadruku swojej sztuki. Tanie płytki bywają opisane odwrotnie.

## Specyfikacja techniczna

| Złącze | Skąd bierze prąd |
| --- | --- |
| `S` | GPIO o tym numerze |
| `V` | 5 V z Uno, gdy zworka `SEL` jest po stronie Arduino |
| `G` | masa Uno |
| niebieski zacisk | osobna szyna. W tym kursie pusta |

Mostek nie bierze prądu silników z `V`. Z `V` później weźmie prąd serwo i czujniki, a to wciąż limit pinu 5 V Uno.

## Budowa i pinout

![Każdy pin Uno to G, V, S](../../../inventory/notes/images/sensor-shield-v5-pinout.svg)

Nałóż nakładkę przy wyłączonym USB i wyłączonym koszyku. Napisy `D0`…`D13` mają się zgadzać z głowicą Uno. Przesunięcie o jeden pin wygina goldpiny i potrafi zewrzeć sąsiadów.

## Zasada działania, krok po kroku

1. Zdejmij cztery przewody `IN` z pinów Uno. Koszyk i `OUT` zostają.
2. Nałóż nakładkę.
3. `IN1` na `D4` `S`, `IN2` na `D7` `S`, `IN3` na `D8` `S`, `IN4` na `D12` `S`.
4. Masę mostka dociągnij do dowolnego `G`, na rysunku jest `D13` `G`. To nadal ta sama masa co czarny przewód koszyka.
5. `V` przy tych złączach zostaw puste.
6. Wgraj ten sam szkic. Koła w powietrzu. Włącz koszyk.

## Schemat podłączenia

![Sygnały na S, zworki ENA i ENB nadal założone](../images/03-shield-logic-wiring.svg)

| L298N | Nakładka | Nie |
| --- | --- | --- |
| `IN1` | `D4` `S` | nie `V` |
| `IN2` | `D7` `S` | nie `V` |
| `IN3` | `D8` `S` | nie `V` |
| `IN4` | `D12` `S` | nie `V` |
| `GND` | `D13` `G` oraz czarny koszyka | |
| `ENA`, `ENB` | zworki zostają | nie wkładaj tu `D5` ani `D6` jeszcze |

## Przykładowy kod

Szkic z [lekcji 02](02-l298n-motor-driver.md). Numery pinów się nie zmieniają, bo nakładka ich nie przesuwa.

## Co może uszkodzić sprzęt

- Nakładka wsadzona rząd niżej. Goldpin wygina się i zwiera 5 V z GPIO.
- Koszyk na niebieski zacisk. Przy `SEL` po stronie Uno ten zacisk jest na szynie 5 V. Sześć woltów pali procesor.
- Przewód mostka w `V` „żeby miał zasilanie”. `V` to 5 V z USB. Silniki mają już `+12V`.
- Zamiana `G` z `V` na późniejszym czujniku. Rób to teraz na sucho: palcem sprawdź nadruk, zanim w lekcji 05 włożysz HC-SR04.

## Weryfikacja

- [ ] Cztery kroki szkicu zgadzają się z kołami, tak jak w lekcji 02.
- [ ] Niebieski zacisk jest pusty, widać go z góry.
- [ ] Zworki `ENA`, `ENB` i `5V_EN` są na miejscu, pin `+5V` mostka jest pusty.

## Dalej

[Lekcja 04 — Pierwsza jazda](04-4wd-drive-and-pwm.md)
