# Lekcja 09 — Kompletny robot

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/09-upgrades-and-expansions.md)

## Cel

Zamknąć budowę. Jedno okablowanie z lekcji 08, dwa szkice do wgrania: omijanie albo linia. Ta lekcja nie dokłada przewodów. Mówi, co sprawdzić przed każdym włączeniem i czego nie podłączać potem.

## Kryteria sukcesu

- [ ] Lista przed startem jest odhaczona na prawdziwym robocie, nie z pamięci.
- [ ] Szkic z lekcji 07 omija karton.
- [ ] Szkic z lekcji 08 trzyma taśmę.
- [ ] Potrafisz powiedzieć, czemu koszyk nie wchodzi na `VIN`, na pin `5V` i na niebieski zacisk.

## Części

Robot po lekcji 08. W okablowaniu są: `arduino-uno-r3`, `sensor-shield-v5`, `l298n-motor-driver`, `gear-motor-tt`, `battery-holder-4aa`, `servo-sg90`, `ultrasonic-hcsr04`, `line-tracker-module`.

## Podstawowe informacje

Kompletny robot z tego zestawu jeździ na USB (logika) i na czterech AA (koła). Głowica i trzy czujniki linii mogą być podłączone naraz. Szkic omijania ich nie czyta. Szkic linii nie rusza serwa. Nie wgrywaj obu naraz: wgrywasz jeden plik.

Tarcze `encoder-disc-tt` dalej leżą w woreczku. Bez `optical-break` nic nie mierzą.

## Specyfikacja techniczna

| Zostaje | Stan |
| --- | --- |
| `5V_EN` | założona, pin `+5V` mostka pusty |
| `ENA` / `ENB` | zworki zdjęte, przewody na `D5` i `D6` |
| `SEL` i niebieski zacisk | zacisk pusty, `V` bierze 5 V z Uno |
| koszyk | tylko `+12V` i `GND` mostka |

## Budowa i pinout

![Okablowanie, którego już nie ruszasz](../images/08-line-robot-wiring.svg)

Górny pokład możesz teraz skręcić, jeśli USB, wyłącznik koszyka i orczyk dalej da się dosięgnąć bez zdejmowania kół.

## Zasada działania, krok po kroku

Przed każdym włączeniem, także „tylko na chwilę”:

1. Koła w powietrzu, jeśli szkic jest nowy albo właśnie ruszałeś przewód.
2. Czerwony koszyka na `+12V`. Czarny na `GND`. Osobny przewód masy do `G` nakładki.
3. Pin `+5V` mostka pusty, `5V_EN` założona.
4. Niebieski zacisk pusty.
5. `D5` i `D6` w pinie w linii z `IN`, nie w tylnym pinie zworki.
6. USB, wgranie, monitor jeśli szkic go używa, dopiero potem koszyk.
7. Ręka na wyłączniku przez pierwszy metr.

Potem wgrywasz albo [lekcję 07](07-obstacle-avoidance.md), albo [lekcję 08](08-line-following.md). Trim z lekcji 04 zostaje w obu.

## Schemat podłączenia

Nowych połączeń nie ma. Jeśli coś odpadło, wróć do rysunku lekcji 08, nie do „podobnego” przewodu w `V`.

## Przykładowy kod

Nie ma trzeciego szkicu. Dwa, które już masz, są programem robota. Przed wgraniem linii ustaw `onLine` tak, jak wyszło ci w lekcji 08. Przed wgraniem omijania ustaw `STOP_CM` tak, jak stało przy kartonie.

## Co może uszkodzić sprzęt

To są przeróbki, których ten kurs nie robi. Każda z nich pali płytkę, gdy zrobi się ją „przy okazji”:

- Koszyk 6 V na `VIN`. Stabilizator Uno chce około 7 V. Przy 6 V 5 V siada i płytka restartuje się w kółko. Na pin `5V` te 6 V wchodzi z pominięciem stabilizatora i pali procesor.
- `battery-snap-9v` na niebieski zacisk albo na pin `5V`. Dziewięć woltów na szynie 5 V kończy Uno i HC-SR04. Jeśli kiedyś zdejmiesz USB, 9 V wchodzi tylko w gniazdo DC albo w `VIN`, koła zostają na koszyku, masa jest wspólna. Mała bateria 9 V i tak siada przy ruchu serwa. To nie jest zaproszenie, żeby podnieść jej napięcie.
- `buck-mp1584` ustawiony „na oko” i wpięty w 5 V. Najpierw miernik na wyjściu, cel 5,0 V, **zanim** przewód dotknie Uno. Potem zdejmujesz `5V_EN` i dopiero wtedy karmisz pin `+5V` mostka. Odwrotna kolejność albo 12 V z przetwornicy na pinie 5 V pali wszystko na szynie.
- `VMS` powyżej około 12 V przy założonej `5V_EN`. Stabilizator na mostku dostaje za dużo. Zworka schodzi, zanim podniesiesz napięcie kół.
- `ECHO` wprost w pin ESP32. To 5 V na logikę 3,3 V. Notatka [HC-SR04](../../../inventory/notes/pl/ultrasonic-hcsr04.md) ma dzielnik. Ten robot zostaje na Uno.
- Ogniwa w koszyku na czas lutowania albo przekładania orczyka. Jeden zwarty przewód grzeje paluszki.

## Weryfikacja

- [ ] Lista siedmiu punktów powyżej zgadza się z robotem, który stoi przed tobą.
- [ ] Jeden karton, szkic 07, skręt zamiast zderzenia.
- [ ] Metr taśmy, szkic 08, środek zostaje nad taśmą.
- [ ] Po jeździe radiator da się dotknąć, a pin `+5V` mostka dalej nie ma przewodu.

## Dalej

Robot z zestawu jest złożony. Kolejny pomiar, którego tu nie ma, to tarcza `encoder-disc-tt` i czujnik `optical-break` z innej półki. Dopóki go nie ma, tarcza zostaje w woreczku.
