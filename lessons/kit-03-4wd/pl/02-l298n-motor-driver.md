# Lekcja 02 — Pierwszy prąd: cztery silniki w powietrzu

**Źródło:** [4WD Kit (AliExpress)](https://pl.aliexpress.com/item/1005006682320516.html) · **Dostępne też:** [English](../en/02-l298n-motor-driver.md)

## Cel

Puścić lewą parę i prawą parę do przodu i do tyłu, z kołami w powietrzu. Zworki `ENA` i `ENB` zostają. Nakładki jeszcze nie ma.

## Kryteria sukcesu

- [ ] Przy komunikacie `LEFT FORWARD` oba lewe koła jadą do przodu, oba prawe stoją.
- [ ] To samo da się powiedzieć o trzech pozostałych krokach.
- [ ] Radiator po próbie jest chłodny albo ledwo ciepły.
- [ ] Górny pokład nadal jest zdjęty, bo kierunek poprawiasz na zaciskach, nie w kodzie.

## Części

| Ilość | Część | id |
| --- | --- | --- |
| 1 | Dolny pokład z lekcji 01 | `chassis-acrylic-4wd`, `gear-motor-tt` |
| 1 | Mostek | `l298n-motor-driver` |
| 1 | Koszyk i 4 świeże AA alkaliczne | `battery-holder-4aa` |
| 1 | Uno i kabel USB | `arduino-uno-r3`, `usb-cable-uno` |
| 1 | Przewody | `jumper-wires` |

Notatka: [L298N](../../../inventory/notes/pl/l298n-motor-driver.md).

## Podstawowe informacje

- Nazwa: dwukanałowy mostek H.
- Jeden kanał to dwa wejścia kierunku i jedno zezwolenie. Zezwolenie jest teraz zwarte zworką, więc kanał jedzie pełną mocą albo stoi.
- Prąd koła idzie z zacisku `+12V`, nie z pinu Uno.
- Dwa silniki jednej strony łączysz równolegle. Ich prądy się sumują.

## Specyfikacja techniczna

| Wejście | Stan w tej lekcji |
| --- | --- |
| `ENA`, `ENB` | zworka założona. Nie wkładaj tu przewodu z Uno |
| `5V_EN` | założona. Pin `+5V` pusty |
| `IN1` | `D4` |
| `IN2` | `D7` |
| `IN3` | `D8` |
| `IN4` | `D12` |
| `+12V` | czerwony z koszyka |
| `GND` | czarny z koszyka i osobny przewód do `GND` Uno |

`IN1` HIGH i `IN2` LOW kręcą kanał w jedną stronę. Odwrotnie w drugą. Oba LOW puszczają kanał. Przy zworkach `ENA`/`ENB` nie ma regulacji prędkości. To przychodzi w lekcji 04.

## Budowa i pinout

![Pinout L298N](../../../inventory/notes/images/l298n-motor-driver-pinout.svg)

Zworka `ENA` siedzi na dwóch pinach. Ten w linii z `IN1`–`IN4` jest wejściem. Ten z tyłu jest związany z 5 V. W tej lekcji zworka zostaje, więc żadnego z nich nie dotykasz przewodem.

## Zasada działania, krok po kroku

1. Postaw pokład na pudełku. Cztery koła wiszą.
2. Wyłącznik koszyka na OFF albo ogniwa wyjęte. USB odłączone.
3. Skręć pary silników jak w tabeli. Dwa druty pod jedną śrubą mają być skręcone, nie włożone obok siebie luźno.
4. Czerwony koszyka na `+12V`, czarny na `GND`, drugi przewód z tego samego `GND` na `GND` Uno.
5. `D4` `D7` `D8` `D12` na `IN1` `IN2` `IN3` `IN4`.
6. Wgraj szkic po USB. Otwórz Serial Monitor, 9600. Dopiero wtedy włącz koszyk.

## Schemat podłączenia

![Próba na stole: zworki ENA i ENB założone](../images/02-l298n-bench-wiring.svg)

| Uno | L298N | Silniki |
| --- | --- | --- |
| `D4` | `IN1` | |
| `D7` | `IN2` | |
| `D8` | `IN3` | |
| `D12` | `IN4` | |
| `GND` | `GND` | |
| | `OUT1` / `OUT2` | lewa para, równolegle |
| | `OUT3` / `OUT4` | prawa para, równolegle |
| | `+12V` | koszyk, czerwony |

Gdy oba lewe koła jadą w tył przy `LEFT FORWARD`, zamień całe `OUT1` z `OUT2`. Gdy jadą przeciw sobie, zamień blaszki tylko tego silnika, który jest zły. Tego samego pilnujesz po prawej na `OUT3` i `OUT4`. Potem już nie ruszasz tej pary w kodzie.

## Przykładowy kod

```cpp
const int IN1 = 4;
const int IN2 = 7;
const int IN3 = 8;
const int IN4 = 12;

void stopAll() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void setup() {
  Serial.begin(9600);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  stopAll();
  Serial.println("wheels off the desk");
  delay(2000);
}

void loop() {
  Serial.println("LEFT FORWARD");
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  delay(1200);
  stopAll();
  delay(600);

  Serial.println("LEFT REVERSE");
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  delay(1200);
  stopAll();
  delay(600);

  Serial.println("RIGHT FORWARD");
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
  delay(1200);
  stopAll();
  delay(600);

  Serial.println("RIGHT REVERSE");
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);
  delay(1200);
  stopAll();
  delay(1500);
}
```

## Co może uszkodzić sprzęt

- Koła na blacie przy pierwszym wgraniu. Auto zjedzie i wyrwie USB. Najpierw powietrze.
- Odwrotny koszyk. Czerwony tylko na `+12V`.
- Brak masy Uno–mostek. Kierunki są losowe, a ludzie wtedy dokładają napięcie „żeby ruszyło”.
- Zdjęta zworka `ENA` albo `ENB` bez przewodu. Kanał jest wyłączony. Nie lecz tego plusem baterii na pinie 5 V.
- Przewód z `D5` w tylny pin zworki `ENA`. To jest 5 V. Gdy pin Uno jest LOW, robi zwarcie. W tej lekcji tam nic nie wkładasz.
- `OUT1` zwarte z `OUT2` wystającą linką. Radiator parzy w kilka sekund. Wyłącz koszyk.
- Długi postój z kołem trzymanym ręką. Jeden TT w zatrzymaniu ciągnie około ampera, dwa na kanale grzeją mostek.

## Weryfikacja

- [ ] Cztery komunikaty zgadzają się z czterema kołami, patrząc od tyłu auta: góra opony jedzie w stronę przodu.
- [ ] W przerwie koła stoją.
- [ ] Radiator da się utrzymać palcem.

## Dalej

[Lekcja 03 — Nakładka](03-sensor-shield-v5.md)
