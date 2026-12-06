# Lekcja 08 — Jazda po linii

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/08-line-following.md)

## Cel

Dołożyć trzy czujniki linii i jechać po czarnej taśmie. Najpierw sam odczyt, koszyk wyłączony. Dopiero `g` w monitorze rusza koła. To jest pełne okablowanie robota z tego zestawu.

## Kryteria sukcesu

- [ ] Nad jasną podłogą i nad taśmą trzy bity się różnią. Potencjometr jest ustawiony na tej podłodze, nie na biurku obok.
- [ ] `g` trzyma środek taśmy na prostym odcinku.
- [ ] Zakręt, na którym taśma schodzi w lewo, ściąga auto w lewo, a nie w przeciwną stronę.
- [ ] Zjazd z taśmy kończy się szukaniem, a nie pełną mocą w ścianę.

## Części

| Ilość | Część | id |
| --- | --- | --- |
| 3 | Czujnik linii | `line-tracker-module` |
| 1 | Płytka przednia | `sensor-board-mount-4wd` |
| 1 | Robot z lekcji 07 | `sensor-shield-v5`, `l298n-motor-driver` |

Notatka: [czujnik linii](../../../inventory/notes/pl/line-tracker-module.md). Głowica z lekcji 06 zostaje. Ten szkic jej nie rusza, ale przewody zostają.

## Podstawowe informacje

Dioda świeci w podłogę z kilku milimetrów. Jasna płyta odbija więcej niż czarna taśma. Komparator daje jeden bit. Trzy bity obok siebie mówią, czy taśma jest pod lewym, środkowym czy prawym czujnikiem. To nie jest kamera.

Potencjometr na płytce ustawia próg. Kręć nim nad docelową podłogą, aż dioda na module zmienia się razem z taśmą.

## Specyfikacja techniczna

| Czujnik | Złącze | Pin `S` |
| --- | --- | --- |
| lewy | `A0` `G` `V` `S` | `A0` |
| środek | `A1` | `A1` |
| prawy | `A2` | `A2` |

Wysokość: kilka milimetrów nad podłogą. Wyżej odbicie znika i trzy bity stoją. Niżej płytka szoruje i zrywa piny.

Ten szkic uznaje `LOW` za „jestem na taśmie”. Jeśli twoja płytka świeci odwrotnie, w funkcji `onLine` zamień `LOW` na `HIGH`. Nie zamieniaj przewodów lewy/prawy, żeby to skompensować.

## Budowa i pinout

![VCC, OUT, GND](../../../inventory/notes/images/line-tracker-module-pinout.svg)

Trzy takie same płytki w rzędzie na przedniej krawędzi. Środek nad taśmą, gdy auto stoi na niej prosto. Lewy i prawy schodzą z taśmy na boki.

## Zasada działania, krok po kroku

1. USB i koszyk wyłączone. Przykręć trzy płytki. Zostaw szczelinę, przez którą widać podłogę, nie szczelinę zerową.
2. `A0` `A1` `A2`: `G` masa, `V` 5 V, `S` na OUT. Nadruk `G V S` jeszcze raz, palcem.
3. Wgraj szkic. Koszyk nadal OFF. Połóż czujniki nad taśmą i obok niej. Serial ma drukować trzy zera i jedynki, które się zmieniają.
4. Potencjometr, po trochu. Cel: taśma daje inny bit niż podłoga na każdym z trzech.
5. Koszyk ON, auto na podłodze, nie na biurku. `g` rusza. `s` puszcza koła. Ręka przy wyłączniku.

## Schemat podłączenia

![Komplet: koła, głowica i trzy czujniki linii](../images/08-line-robot-wiring.svg)

| Czujnik | Nakładka |
| --- | --- |
| lewy VCC, OUT, GND | `A0` `V`, `S`, `G` |
| środek | `A1` |
| prawy | `A2` |

Reszta pinów jak w lekcji 06.

## Przykładowy kod

```cpp
const int ENA = 5, IN1 = 4, IN2 = 7;
const int ENB = 6, IN3 = 8, IN4 = 12;
const int LEFT_PIN = A0, MID_PIN = A1, RIGHT_PIN = A2;
const int CRUISE = 150;
float LEFT_TRIM = 1.00f;
float RIGHT_TRIM = 1.00f;
bool run = false;
int search = 1;

bool onLine(int pin) { return digitalRead(pin) == LOW; }

void drive(int left, int right) {
  left = constrain((int)(left * LEFT_TRIM), -255, 255);
  right = constrain((int)(right * RIGHT_TRIM), -255, 255);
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
  pinMode(LEFT_PIN, INPUT);
  pinMode(MID_PIN, INPUT);
  pinMode(RIGHT_PIN, INPUT);
  drive(0, 0);
  Serial.println("holder OFF until bits look right, then g");
}

void loop() {
  bool left = onLine(LEFT_PIN);
  bool mid = onLine(MID_PIN);
  bool right = onLine(RIGHT_PIN);
  if (Serial.available()) {
    char key = Serial.read();
    if (key == 'g') run = true;
    if (key == 's') { run = false; drive(0, 0); }
  }
  Serial.print(left); Serial.print(mid); Serial.println(right);
  if (!run) { delay(150); return; }
  if (mid && !left && !right) { search = 1; drive(CRUISE, CRUISE); }
  else if (left && !right) { search = -1; drive(CRUISE / 3, CRUISE); }
  else if (right && !left) { search = 1; drive(CRUISE, CRUISE / 3); }
  else if (!left && !mid && !right) drive(search < 0 ? 0 : CRUISE, search < 0 ? CRUISE : 0);
  else drive(CRUISE, CRUISE);
  delay(20);
}
```

Gdy trzy bity stoją w miejscu i auto jedzie prosto w cokolwiek, to potencjometr, nie mostek. `s`, koszyk OFF, kręć.

## Co może uszkodzić sprzęt

- Czujnik przykręcony na styk z podłogą. Pierwszy zakręt urywa płytkę albo pin.
- `g` na biurku. Taśma kończy się przy krawędzi, a szkic na braku linii skręca.
- Trzy bity na stałe 0 albo na stałe 1 i mimo to `g`. Auto nie widzi taśmy i jedzie, aż stanie kołami w ścianie. Postój grzeje mostek.
- Zamiana lewego z prawym „bo skręca odwrotnie”, zanim sprawdzisz `onLine`. Najpierw bit, potem przewód.

## Weryfikacja

- [ ] Nad taśmą i obok niej Serial zmienia bity, koszyk jeszcze wyłączony.
- [ ] Prosta taśma, około metra, zostaje pod środkowym czujnikiem.
- [ ] `s` puszcza koła, zanim zdejmiesz auto ręką.

## Dalej

[Lekcja 09 — Kompletny robot](09-upgrades-and-expansions.md)
