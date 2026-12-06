# Lekcja 00 — Zasilanie, zanim cokolwiek podłączysz

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/00-kit-overview-and-power.md)

## Cel

Ustalić, jak ten kurs składa robota i które dwa przewody wolno dotknąć baterii. Po tej lekcji jeszcze nic nie lutujesz i nie włączasz koszyka.

## Kryteria sukcesu

- [ ] Wiesz, co stoi na dolnym pokładzie, a co na górnym.
- [ ] Potrafisz pokazać jedyne dozwolone miejsce dla plusa koszyka 4×AA: zacisk `+12V` na `l298n-motor-driver`.
- [ ] Wiesz, że pin `+5V` tego modułu zostaje pusty, dopóki zworka `5V_EN` jest założona.
- [ ] Wiesz, że niebieski zacisk nakładki zostaje pusty przez cały kurs.

## Części

Cały zestaw jest w [spisie kit-03](../../../inventory/kits/kit-03-4wd.md). W tej lekcji oglądasz, nie podłączasz:

| Ilość | Część | id |
| --- | --- | --- |
| 1 | Arduino Uno | `arduino-uno-r3` |
| 1 | Nakładka Sensor Shield V5 | `sensor-shield-v5` |
| 1 | Mostek L298N | `l298n-motor-driver` |
| 4 | Silnik TT | `gear-motor-tt` |
| 1 | Koszyk 4×AA | `battery-holder-4aa` |
| 1 | Serwo SG90 | `servo-sg90` |
| 1 | HC-SR04 | `ultrasonic-hcsr04` |
| 3 | Czujnik linii | `line-tracker-module` |

Notatki tych części: [L298N](../../../inventory/notes/pl/l298n-motor-driver.md), [koszyk](../../../inventory/notes/pl/battery-holder-4aa.md), [nakładka](../../../inventory/notes/pl/sensor-shield-v5.md), [silnik](../../../inventory/notes/pl/gear-motor-tt.md), [serwo](../../../inventory/notes/pl/servo-sg90.md), [HC-SR04](../../../inventory/notes/pl/ultrasonic-hcsr04.md), [linia](../../../inventory/notes/pl/line-tracker-module.md).

## Podstawowe informacje

Robot na końcu kursu ma cztery koła, mostek, Uno z nakładką, głowicę (serwo + HC-SR04) i trzy czujniki linii. Jeden szkic omija przeszkody, drugi jedzie po linii. Okablowanie od lekcji 04 już się nie rozjeżdża: dokładamy piny, nie przekładasz starych.

Logika (Uno, czujniki, sygnał serwa) żyje z USB. Prąd silników żyje z czterech AA i wchodzi tylko w mostek. Te dwie szyny spotykają się wyłącznie na masie.

## Specyfikacja techniczna

| Szyna | Skąd | Dokąd | Czego nie robić |
| --- | --- | --- | --- |
| Silniki | 4×AA alkaliczne, około 6 V | zacisk `+12V` i `GND` L298N | nie na `5V`, nie na `VIN`, nie na niebieski zacisk nakładki |
| Logika | USB, 5 V | Uno, a przez nakładkę czujniki i serwo | nie z pinu `+5V` mostka przy założonej zworce |
| GPIO | 5 V, do około 20 mA | sygnały mostka, TRIG, serwo | nie zasila silnika ani serwa |

Cztery silniki przy zablokowanych kołach potrafią na chwilę pociągnąć kilka amperów. Pin Uno tego nie przeżyje. Mostek bierze ten prąd z baterii.

Na L298N zostaje około 2 V. Z 6 V na koła schodzi około 4 V. Cztery akumulatorki NiMH to około 4,8 V na wejściu i koła mogą nie ruszyć na dywanie. Do tego kursu weź świeże alkaliczne.

## Budowa i pinout

![Jedyna dozwolona sieć zasilania](../images/00-power-wiring.svg)

![Pinout L298N](../../../inventory/notes/images/l298n-motor-driver-pinout.svg)

Napis `+12V` na mostku jest historyczny. Przy czterech AA i tak wkręcasz tam czerwony przewód koszyka. Czarny idzie na `GND` obok. Trzeci zacisk, `+5V`, w tym kursie zostaje pusty.

## Zasada działania, krok po kroku

1. Koszyk daje prąd silnikom przez mostek. Uno go nie widzi, dopóki nie ma wspólnej masy.
2. USB daje 5 V dla Uno, czujników i sygnału serwa.
3. Zworka `5V_EN` karmi logikę samego mostka z jego stabilizatora. Przy 6 V ten stabilizator jest słaby, ale przy teście na USB zwykle wystarcza samej logice mostka.
4. Gdyby dioda mostka świeciła, a wejścia `IN` były ignorowane: wyłącz USB i baterię, **zdejmij** `5V_EN` i dopiero wtedy połącz 5 V z nakładki z pinem `+5V`. Oba naraz (zworka i przewód z Uno) spinają dwa źródła 5 V.
5. Nakładka nie zwiększa prądu pinu 5 V. Niebieski zacisk `EXT` zostaje pusty. Zworka `SEL` ma tak zostać, żeby `V` na złączach brało 5 V z Uno, nie z tego zacisku.

## Schemat podłączenia

Na tym etapie nie skręcasz przewodów. Zapamiętaj tabelę, bo każda następna lekcja jej używa.

| Skąd | Dokąd | Na stałe |
| --- | --- | --- |
| koszyk czerwony | L298N `+12V` | tak |
| koszyk czarny | L298N `GND` | tak |
| Uno `GND` | L298N `GND` | tak, osobny przewód |
| USB | gniazdo Uno | tak, przez cały kurs na biurku |
| L298N `+5V` | nigdzie | dopóki `5V_EN` jest założona |
| niebieski zacisk nakładki | nigdzie | cały kurs |

Mapa pinów, której nie zmieniamy od lekcji 04:

| Funkcja | Pin nakładki |
| --- | --- |
| Lewa prędkość `ENA` | `D5` `S` |
| Lewy kierunek `IN1` / `IN2` | `D4` `S` / `D7` `S` |
| Prawa prędkość `ENB` | `D6` `S` |
| Prawy kierunek `IN3` / `IN4` | `D8` `S` / `D12` `S` |
| Serwo | `D9` `G` `V` `S` |
| HC-SR04 TRIG / ECHO | `D10` `S` / `D11` `S` |
| Linia lewo / środek / prawo | `A0` / `A1` / `A2` |

`D5` i `D6` to PWM na Timer0. Biblioteka `Servo.h` zajmuje Timer1 i psuje PWM na `D9` i `D10`. Dlatego serwo jest na `D9`, a prędkość kół zostaje na `D5` i `D6`. `TRIG` na `D10` jest zwykłym impulsem, nie `analogWrite`.

## Przykładowy kod

W tej lekcji nie ma szkicu. Miernik na koszyku, przed wkręceniem przewodów, ma pokazać około 6 V i czerwony ma być plusem. Jedno ogniwo odwrotnie daje około 3 V albo mniej.

## Co może uszkodzić sprzęt

- Plus baterii na pinie `5V` Uno albo na `V` nakładki pali ATmega i czujniki. 6 V to za dużo na szynę 5 V.
- Plus baterii na niebieskim zacisku przy zworce `SEL` robi to samo, bo ten zacisk jest wtedy związany z szyną 5 V.
- `5V_EN` założona i równocześnie przewód z Uno `5V` na pin `+5V` mostka. Najpierw zworka schodzi, potem przewód.
- Silnik wprost w GPIO. Prąd postoju jednego TT bywa około ampera.
- Metalowy stół albo luźna śrubka M3 pod spodem Uno. Akryl izoluje, śrubka nie.
- Zwarcie czerwonych i czarnych przewodów koszyka. Ogniwa się grzeją. Rozłącz, zanim zaczniesz szukać zapachu.

## Weryfikacja

- [ ] Na rysunku plus koszyka wchodzi tylko w `+12V`.
- [ ] Pin `+5V` mostka nie ma przewodu.
- [ ] Potrafisz wskazać `D5`, `D6` i `D9` i powiedzieć, czemu serwo nie jedzie na `D5`.

## Dalej

[Lekcja 01 — Podwozie](01-chassis-assembly.md)
