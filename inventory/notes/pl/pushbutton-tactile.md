# Przycisk taktowy

## Podstawowe informacje

- Nazwa: przycisk chwilowy.
- Model: tact switch, cztery nóżki, styki zwarte parami po bokach.
- Typ: wejście.
- Zastosowanie: klik, który trwa dopóki trzymasz.
- Zasada działania: wciśnięcie zwiera dwie strony. Bez pull-upu pin pływa. `INPUT_PULLUP` trzyma HIGH, a przycisk do masy daje LOW.
- Producent: element z zestawu.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Styk | chwilowy, normalnie otwarty |
| Nóżki | cztery. Dwie po jednej stronie są już zwarte |
| Interfejs | GPIO z `INPUT_PULLUP` |
| Drgania | kilka milisekund po wciśnięciu i puszczeniu |

## Budowa i pinout

![Przycisk: dwie strony styku](../images/pushbutton-tactile-pinout.svg)

Przycisk ma cztery nóżki i szczelinę w obudowie. Nóżki po jednej stronie szczeliny są ze sobą zwarte na stałe. Do układu bierzesz jedną nóżkę z lewej i jedną z prawej. Na płytce stykowej wygodnie siada w poprzek kanału.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| A | jedna strona | do D2 |
| B | druga strona | do GND |

## Zasada działania, krok po kroku

1. W spoczynku pull-up trzyma D2 w HIGH.
2. Wciśnięcie zwiera D2 do masy.
3. Puszczenie oddaje pin pull-upowi. Przez kilka milisekund styk jeszcze drga.

## Schemat podłączenia

![D2 i GND, pull-up w pinie](../images/pushbutton-tactile-wiring.svg)

Jedna strona na D2, druga na GND. Bez rezystora do 5 V, bo pull-up jest w pinie.

| Arduino Uno | Przycisk taktowy | Uwagi |
| --- | --- | --- |
| D2 | jedna strona | `INPUT_PULLUP` |
| GND | druga strona | wciśnięcie daje LOW |

Okablowanie i schemat ideowy: [lekcja 03](/pl/components/03-button-input-pullup/).

## Przykładowy kod

Bez biblioteki. Prosty próg czasu odrzuca drgania.

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(2, INPUT_PULLUP);
}

void loop() {
  if (digitalRead(2) == LOW) {
    delay(20);
    if (digitalRead(2) == LOW) Serial.println("down");
    while (digitalRead(2) == LOW) {}
  }
}
```

`down` raz na wciśnięcie. Seria napisów bez trzymania palca to pływający pin: brak `INPUT_PULLUP` albo obie nóżki z tej samej, już zwartej strony.

## Ograniczenia i problemy

- Dwie nóżki z jednej strony nie zwierają nic przy wciśnięciu, bo już są zwarte.
- Bez filtru jedno kliknięcie wygląda jak kilka.

## Zastosowania

- Start, zatwierdzenie, zmiana trybu.

## Źródła

- Lekcja w tym repozytorium: [lekcja 03](/pl/components/03-button-input-pullup/).
