# Moduł temperatury (KY-013 / KY-028)

## Podstawowe informacje

- Nazwa: moduł temperatury na płytce.
- Model: w zestawach to zwykle KY-013 (sam NTC i rezystor) albo KY-028 (NTC plus komparator). Sprawdź nadruk.
- Typ: sensor.
- Zastosowanie: ten sam pomiar co goły termistor, bez składania dzielnika.
- Zasada działania: na płytce jest termistor NTC i rezystor. AO daje napięcie dzielnika. Płytka z DO dodatkowo porównuje to napięcie z progiem potencjometru.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 5 V |
| Czujnik | NTC, zwykle 10 kΩ przy 25 °C |
| Interfejs | AO analogowe. DO cyfrowe tylko na płytkach z komparatorem |
| Próg DO | potencjometr na płytce, jeśli jest |

## Budowa i pinout

![Moduł temperatury: VCC, AO, GND](../images/temp-sensor-module-pinout.svg)

Trzy albo cztery piny. Przy trzech zwykle jest VCC, S i GND, ale część płytek KY-013 ma zamienione opisy S i minusa. Przy czterech dochodzi DO. Zanim uwierzysz nadrukowi, sprawdź, który pin jest na stałe zwarty z masą płytki.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis + albo VCC | zasilanie 5 V |
| AO / S | napis S albo AO | napięcie dzielnika do A0 |
| DO | czwarty pin, jeśli jest | wyjście komparatora |
| GND | napis − albo GND | masa |

## Zasada działania, krok po kroku

1. Moduł zasila dzielnik NTC z własnego VCC.
2. AO śledzi temperaturę nieliniowo, tak jak goły termistor.
3. Na KY-028 pokrętło ustawia próg, a DO zmienia stan, gdy napięcie go przekroczy.

## Wzory

Gdy płytka ma NTC 10 kΩ i rezystor 10 kΩ, używasz tego samego równania Bety co przy gołym `thermistor-10k`. Najpierw potwierdź układ dzielnika omomierzem, bo część modułów ma termistor na dole, a rezystor na górze, i wzór na rezystancję się odwraca.

## Schemat podłączenia

![Uno: A0 do AO](../images/temp-sensor-module-wiring.svg)

AO do A0. DO, jeśli jest, do dowolnego pinu cyfrowego.

| Arduino Uno | Moduł temperatury (KY-013 / KY-028) | Uwagi |
| --- | --- | --- |
| 5V | VCC | zasilanie |
| GND | GND | wspólna masa |
| A0 | AO | surowe napięcie |

Okablowanie i schemat ideowy: [lekcja 22](/pl/components/22-temperature-and-humidity-sensors/).

## Przykładowy kod

Interfejs analogowy nie wymaga biblioteki. Ten szkic wypisuje surowy ADC, zanim dobierzesz wzór do swojej płytki.

```cpp
void setup() {
  Serial.begin(9600);
}

void loop() {
  Serial.println(analogRead(A0));
  delay(500);
}
```

W pokoju odczyt powinien siedzieć w środku skali i spadać albo rosnąć, gdy chuchniesz na czujnik. Kierunek mówi, czy termistor jest na górze dzielnika. Skrajne 0 albo 1023 oznacza złą nóżkę albo złą polaryzację.

## Ograniczenia i problemy

- Zamienione napisy S i − na KY-013 dają stałe zero albo stałe 1023.
- Potencjometr na KY-028 nie kalibruje stopni. Przesuwa tylko próg DO.
- Bez znajomości Bety i układu dzielnika surowy ADC nie jest temperaturą.

## Zastosowania

- Szybki próg temperatury bez lutowania dzielnika.
- Porównanie z LM35 i DS18B20 na jednej lekcji.

## Źródła

- Lekcja w tym repozytorium: [lekcja 22](/pl/components/22-temperature-and-humidity-sensors/).
