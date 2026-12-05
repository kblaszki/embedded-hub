# 7-segment, wspólna katoda

## Podstawowe informacje

- Nazwa: wyświetlacz 7-segmentowy ze wspólną katodą.
- Model: ten sam rodzaj kostki co `7seg-1digit`, gdy potwierdziłeś, że COM idzie do masy, a segment zapala HIGH.
- Typ: wyświetlacz.
- Zastosowanie: jedna cyfra. Ten wpis jest po to, żeby nie pomylić elektrody wspólnej z osobną sztuką w pudełku.
- Zasada działania: wszystkie katody segmentów są złączone. Prąd wchodzi od anody segmentu, przez rezystor, i wychodzi wspólną katodą do masy.
- Producent: element z zestawu. Ilość w `parts.yaml` nie jest policzona osobno od `7seg-1digit`.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| COM | do GND |
| Segment | HIGH zapala, przez 220 Ω |
| Prąd | około 10–15 mA na kreskę |
| Test elektrody | COM na 5 V i segment na LOW, jeśli ta kostka jednak jest wspólną anodą |

## Budowa i pinout

![Wspólna katoda: COM do masy](../images/7seg-common-cathode-pinout.svg)

Układ nóżek jest ten sam co w nocie `7seg-1digit`. Zanim zaufasz nazwie wpisu, zrób próbę: COM do GND, jedna kreska przez 220 Ω do 5 V. Świeci, to katoda. Nie świeci, a świeci przy COM na 5 V i kresce do masy, to anoda.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| COM | dwa środkowe piny, 3 i 8 | katoda do GND |
| a-g, DP | pozostałe piny, jak w 7seg-1digit | anody segmentów |

## Zasada działania, krok po kroku

1. Potwierdzasz elektrodę próbą jednej kreski.
2. COM idzie na GND.
3. Każdy segment dostaje własny 220 Ω i pin GPIO.

## Schemat podłączenia

![COM do GND, segmenty przez 220 Ω](../images/7seg-common-cathode-wiring.svg)

Okablowanie jest identyczne jak przy `7seg-1digit`.

| Arduino Uno | 7-segment, wspólna katoda | Uwagi |
| --- | --- | --- |
| GND | COM | wspólna katoda |
| D2-D9 | a-g, DP | 220 Ω na każdy segment |

Okablowanie i schemat ideowy: [lekcja 18](/pl/components/18-seven-segment-displays/).

## Przykładowy kod

Użyj szkicu z noty `7seg-1digit`. Maska HIGH = świeci.

```cpp
void setup() {
  pinMode(2, OUTPUT);
  digitalWrite(2, HIGH);
}

void loop() {}
```

Jedna kreska po tym szkicu, przy D2 na segmencie a przez 220 Ω i COM na GND, potwierdza wspólną katodę. Ciemno znaczy złą elektrodę albo zły pin segmentu.

## Ograniczenia i problemy

- Wpis może być tą samą sztuką co `7seg-1digit`. Nie zakładaj, że masz dwa wyświetlacze.
- Wspólna anoda z COM na masie nie zaświeci.

## Zastosowania

- Ta sama cyfra co w `7seg-1digit`, po potwierdzeniu katody.

## Źródła

- Lekcja w tym repozytorium: [lekcja 18](/pl/components/18-seven-segment-displays/).
