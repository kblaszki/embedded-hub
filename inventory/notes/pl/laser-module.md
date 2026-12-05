# Moduł lasera

## Podstawowe informacje

- Nazwa: moduł diody laserowej.
- Model: klasa KY-008, światło widzialne około 650 nm.
- Typ: aktuator.
- Zastosowanie: wskaźnik na ścianę, bariera z fotorezystorem po drugiej stronie.
- Zasada działania: dioda laserowa świeci wąską wiązką, gdy dostaje prąd. Na module jest już rezystor. Wiązka jest mała i jasna. Nie patrzysz w okno diody i nie celujesz w oczy.
- Producent: moduł z zestawu, bez jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie | 5 V |
| Prąd | typowo poniżej 30 mA, rezystor jest na płytce |
| Barwa | czerwona, około 650 nm |
| Sterowanie | S na HIGH włącza. To nie jest PWM do ściemniania w sposób bezpieczny dla diody |

## Budowa i pinout

![Laser: S, plus, minus](../images/laser-module-pinout.svg)

Trzy piny: S, VCC albo środkowy plus, i minus. Na części płytek S i VCC są złączone zworką i moduł świeci od samego zasilania. Zdejmij zworkę, jeśli chcesz sterować z GPIO.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| S | napis S | włączenie z GPIO |
| + | VCC albo środkowy | 5 V |
| − | napis − albo GND | masa |

## Zasada działania, krok po kroku

1. HIGH na S puszcza prąd przez diodę.
2. Na ścianie widać punkt.
3. LOW gasi punkt.

## Schemat podłączenia

![Uno: D8 do S](../images/laser-module-wiring.svg)

Cel na ścianę, zanim podłączysz zasilanie. S na D8.

| Arduino Uno | Moduł lasera | Uwagi |
| --- | --- | --- |
| 5V | + | zasilanie |
| GND | − | masa |
| D8 | S | włączenie |

Okablowanie i schemat ideowy: [lekcja 17](/pl/components/17-laser-and-ir-remote/).

## Przykładowy kod

Zwykłe wyjście. Nie używaj tego szkicu, patrząc w diodę.

```cpp
void setup() { pinMode(8, OUTPUT); }

void loop() {
  digitalWrite(8, HIGH);
  delay(200);
  digitalWrite(8, LOW);
  delay(800);
}
```

Punkt na ścianie miga. Brak punktu przy ciepłej płytce: zła polaryzacja albo zworka zdjęta i S niepodłączone. Nie sprawdzasz wiązki oczami.

## Ograniczenia i problemy

- Wiązka w oko uszkadza wzrok, nawet przy „małym” module z zestawu.
- Błyszcząca powierzchnia odbija punkt w losowe miejsce.
- PWM może być poza zakresem prądu, do którego dioda jest ustawiona rezystorem. Zostaw przy włącz/wyłącz.

## Zastosowania

- Wskaźnik na ścianę sterowany pinem.
- Bariera: fotorezystor widzi punkt albo jego brak.

## Źródła

- Lekcja w tym repozytorium: [lekcja 17](/pl/components/17-laser-and-ir-remote/).
