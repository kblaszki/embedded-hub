# MPU6050 (GY-521)

## Podstawowe informacje

- Nazwa: sześcioosiowy moduł IMU, akcelerometr i żyroskop.
- Model: płytka klasy GY-521 z układem MPU6050.
- Typ: sensor.
- Zastosowanie: przechył, obrót, prosty poziomica, wykrycie upadku.
- Zasada działania: moduł nie podaje kąta w stopniach. Mierzy przyspieszenie (w tym grawitację) i prędkość kątową. Kąt liczysz sam.
- Producent: moduł zgodny z GY-521. Zestawy nie podają jednej marki.

## Specyfikacja techniczna

| Parametr | Wartość |
| --- | --- |
| Napięcie zasilania | 3,3 V na sam układ. Na GY-521 pin VCC często idzie przez stabilizator i znosi 5 V. Sprawdź, czy na płytce jest LDO |
| Pobór prądu | typowo około 3,5 mA po wybudzeniu |
| Akcelerometr | domyślnie ±2 g, 16384 jednostek na 1 g |
| Żyroskop | domyślnie ±250 °/s, 131 jednostek na 1 °/s |
| Interfejs | I2C, adres 0x68 gdy AD0 jest na masie, 0x69 gdy AD0 jest na HIGH |
| Rejestry danych | 14 bajtów od 0x3B: przyspieszenie, temperatura, żyroskop |

## Budowa i pinout

![Pinout GY-521: VCC, GND, SCL, SDA, AD0, INT](../images/gyro-module-pinout.svg)

Złote piny są w jednym rzędzie na krawędzi. Napisy VCC, GND, SCL, SDA, XDA, XCL, AD0, INT są przy pinach. XDA i XCL służą do doklejenia zewnętrznego magnetometru i w tym zestawie zostają wolne. INT też może zostać wolny, dopóki nie używasz przerwania.

| Pin | Gdzie go szukać | Funkcja |
| --- | --- | --- |
| VCC | napis VCC | zasilanie. 5 V tylko gdy na płytce jest stabilizator |
| GND | napis GND | masa wspólna |
| SCL | napis SCL | zegar I2C, na Uno to A5 |
| SDA | napis SDA | dane I2C, na Uno to A4 |
| AD0 | napis AD0 | wybór adresu. Masa albo brak połączenia daje 0x68 |
| INT | napis INT | wyjście przerwania, opcjonalne |

## Zasada działania, krok po kroku

1. Po włączeniu zasilania MPU6050 śpi. Zapis `0x00` do rejestru `0x6B` (`PWR_MGMT_1`) go budzi.
2. Odczyt 14 bajtów od rejestru `0x3B` daje Ax, Ay, Az, temperaturę i Gx, Gy, Gz jako liczby 16-bitowe ze znakiem.
3. W spoczynku jedna oś akcelerometru pokazuje około 1 g. To jest kierunek pionu, nie ruch.
4. Kąt przechyłu liczysz z akcelerometru. Żyroskop dodajesz dopiero wtedy, gdy kąt ma nadążać za szybkim ruchem.

## Wzory

Przy domyślnym zakresie `g = raw / 16384`. Kąt wokół osi poprzecznej, w stopniach:

`pitch = atan2(-ax, sqrt(ay * ay + az * az)) * 180 / pi`

`roll` powstaje tak samo, z zamianą `ax` na `ay`. To jest kąt względem grawitacji. W swobodnym spadku akcelerometr widzi zero i ten wzór przestaje mieć sens.

## Schemat podłączenia

![Uno: A4 do SDA, A5 do SCL](../images/gyro-module-wiring.svg)

Na Uno SDA to A4, SCL to A5. Na ESP32 domyślne I2C to GPIO21 (SDA) i GPIO22 (SCL), a zasilanie bierz z 3V3. AD0 do masy utrwala adres 0x68.

| Arduino Uno | MPU6050 (GY-521) | Uwagi |
| --- | --- | --- |
| 5V albo 3.3V | VCC | 3.3V, gdy na płytce nie ma LDO |
| GND | GND | wspólna masa |
| A4 | SDA | dane I2C |
| A5 | SCL | zegar I2C |
| GND | AD0 | adres 0x68 |

Okablowanie i schemat ideowy: [lekcja 26](/pl/components/26-gyro-mpu6050-i2c/).

## Przykładowy kod

Interfejs to I2C. Biblioteka nie jest wymagana. `Wire` wystarcza. Rejestr `0x75` (`WHO_AM_I`) powinien zwrócić `0x68`.

```cpp
#include <Wire.h>

constexpr uint8_t MPU_ADDR = 0x68;

int16_t read16(uint8_t reg) {
  Wire.beginTransmission(MPU_ADDR);
  Wire.write(reg);
  Wire.endTransmission(false);
  Wire.requestFrom(MPU_ADDR, (uint8_t)2);
  return (int16_t)((Wire.read() << 8) | Wire.read());
}

void setup() {
  Serial.begin(9600);
  Wire.begin();
  Wire.beginTransmission(MPU_ADDR);
  Wire.write(0x6B);
  Wire.write(0x00);
  Wire.endTransmission();
}

void loop() {
  int16_t ax = read16(0x3B);
  int16_t ay = read16(0x3D);
  int16_t az = read16(0x3F);
  float pitch = atan2((float)-ax, sqrt((float)ay * ay + (float)az * az)) * 180.0f / PI;
  Serial.println(pitch, 1);
  delay(50);
}
```

Wydruk to kąt w stopniach, nie surowa jednostka. Wartość około 0 oznacza, że oś X leży w poziomie. Brak odpowiedzi na `0x68` oznacza zły adres, brak masy albo układ, który nadal śpi.

## Ograniczenia i problemy

- Sam akcelerometr trzęsie się od drgań. Do płynnego kąta trzeba uśredniania albo żyroskopu.
- Żyroskop płynie. Całkowanie prędkości kątowej bez korekty z akcelerometru rozjeżdża się po minutach.
- Dwa moduły na jednej magistrali wymagają różnych AD0. Oba na 0x68 się zagłuszają.
- Podanie 5 V na płytkę bez stabilizatora niszczy MPU6050.

## Zastosowania

- Poziomica, która zapala diodę powyżej 25°.
- Wykrycie przewrócenia robota.
- Sterowanie nachyleniem w prostej zabawce.

## Źródła

- Lekcja w tym repozytorium: [lekcja 26](/pl/components/26-gyro-mpu6050-i2c/).
