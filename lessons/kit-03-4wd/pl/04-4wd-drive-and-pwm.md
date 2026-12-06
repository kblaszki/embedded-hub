# Lekcja 04 — Pierwsza jazda

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/04-4wd-drive-and-pwm.md)

## Cel

Zdjąć zworki `ENA` i `ENB`, podać PWM z `D5` i `D6` i przejechać metr po podłodze. Najpierw ten sam test w powietrzu.

## Kryteria sukcesu

- [ ] Klawisz `w` w Serial Monitorze rusza wszystkie cztery koła do przodu i puszcza je po chwili.
- [ ] `a` kręci w miejscu w lewo, `d` w prawo, `x` jedzie w tył, `s` staje od razu.
- [ ] Na podłodze auto jedzie mniej więcej prosto. Korekta jest w `LEFT_TRIM` / `RIGHT_TRIM`, nie w zamianie pinów.
- [ ] Poniżej progu ruszania silniki nie piszczą w miejscu dłużej niż próbę.

## Części

To, co zostało po lekcji 03: `l298n-motor-driver`, `sensor-shield-v5`, `arduino-uno-r3`, `gear-motor-tt`, `battery-holder-4aa`, `jumper-wires`.

## Podstawowe informacje

`analogWrite` na `D5` i `D6` ustawia średnie napięcie kanału. Kierunek nadal robią `IN1`–`IN4`. Zworka na `ENA` zwiera zezwolenie na stałe i PWM wtedy nie dochodzi. Dlatego zworka schodzi, zanim podepniesz `D5`.

Dwa tanie silniki TT różnią się prędkością. Mnożnik 0,92 po jednej stronie prostuje tor lepiej niż gięcie mocowania.

## Specyfikacja techniczna

| Sygnał | Pin | Uwaga |
| --- | --- | --- |
| `ENA` | `D5` | pin w linii z `IN1`–`IN4`, nie ten z tyłu zworki |
| `ENB` | `D6` | tak samo |
| próg ruszania | często 130–160 przy 4×AA | niżej silnik piszczy i grzeje się bez ruchu |
| jazda | około 170 | na gładkiej podłodze, koła już ustawione w lekcji 02 |

## Budowa i pinout

Zworka `ENA` ma dwa piny. Zdejmij ją i schowaj. Przewód z `D5` `S` wchodzi w pin, który był w jednej linii z `IN1`. Drugi, odsunięty do tyłu płytki, zostaje pusty. To jest 5 V.

## Zasada działania, krok po kroku

1. USB i koszyk wyłączone.
2. Zdejmij zworki `ENA` i `ENB`.
3. `D5` `S` na `ENA`, `D6` `S` na `ENB`. Reszta z lekcji 03 bez zmian.
4. Wgraj szkic. Koła w powietrzu. Monitor 9600, linia kończy się znakiem nowej linii.
5. `w`, potem `s`. Dopiero gdy para lewa i prawa jadą do przodu, zdejmij auto z pudełka.
6. Na podłodze jeden metr, ręka nad wyłącznikiem koszyka. Jeśli ściąga w prawo, zmniejsz `RIGHT_TRIM` o 0,05 i wgraj jeszcze raz.

## Schemat podłączenia

![ENA na D5, ENB na D6, zworki zdjęte](../images/04-pwm-drive-wiring.svg)

| L298N | Nakładka |
| --- | --- |
| `ENA` | `D5` `S` |
| `IN1` / `IN2` | `D4` `S` / `D7` `S` |
| `ENB` | `D6` `S` |
| `IN3` / `IN4` | `D8` `S` / `D12` `S` |
| `GND` | `G` i czarny koszyka |
| `+12V` | czerwony koszyka |

## Przykładowy kod

```cpp
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;
const int CRUISE = 170;
float LEFT_TRIM = 1.00f;
float RIGHT_TRIM = 1.00f;

void drive(int left, int right) {
  left = constrain(left, -255, 255);
  right = constrain(right, -255, 255);
  digitalWrite(IN1, left >= 0 ? HIGH : LOW);
  digitalWrite(IN2, left >= 0 ? LOW : HIGH);
  digitalWrite(IN3, right >= 0 ? HIGH : LOW);
  digitalWrite(IN4, right >= 0 ? LOW : HIGH);
  analogWrite(ENA, abs(left));
  analogWrite(ENB, abs(right));
}

void setup() {
  Serial.begin(9600);
  pinMode(ENA, OUTPUT);
  pinMode(ENB, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  drive(0, 0);
  Serial.println("w a s d x, wheels up first");
}

void loop() {
  if (!Serial.available()) return;
  char key = Serial.read();
  int left = CRUISE * LEFT_TRIM;
  int right = CRUISE * RIGHT_TRIM;
  if (key == 'w') drive(left, right);
  else if (key == 'x') drive(-left, -right);
  else if (key == 'a') drive(-left, right);
  else if (key == 'd') drive(left, -right);
  else if (key == 's') drive(0, 0);
}
```

`s` jest hamulcem tylko w tym sensie, że zezwolenie spada do zera. Koła się toczą chwilę. To ma być łagodne. Nie trzymaj `w`, gdy auto jest przy krawędzi stołu.

## Co może uszkodzić sprzęt

- `D5` w tylny pin zworki. Przy `analogWrite` pin bywa LOW przez większość okresu i zwiera 5 V mostka do masy. Wyłącznik, popraw pin, dopiero potem prąd.
- Zworka zostawiona i przewód obok niej. PWM nie działa, koła jadą pełną mocą. Zdejmij zworkę, nie dokładaj drugiego przewodu.
- Piszczenie w miejscu przez minutę. Przekładnia i mostek grzeją się bez jazdy. Podnieś `CRUISE` albo wyłącz.
- Pierwszy przejazd bez ręki przy wyłączniku. Metr, nie korytarz.
- Trzymanie koła, żeby „zobaczyć prąd”. Postój pod prądem dobija radiator.

## Weryfikacja

- [ ] W powietrzu `w` kręci cztery koła do przodu, `s` je puszcza.
- [ ] Na podłodze metr do przodu kończy się mniej więcej w osi startu.
- [ ] Radiator po minucie jazdy da się dotknąć.

## Dalej

[Lekcja 05 — Odległość](05-ultrasonic-distance.md)
