# Lekcja 26 — 6-osiowy żyroskop i akcelerometr MPU6050 (I2C)

| Pole | Wartość |
|------|---------|
| **Stage** | Buses |
| **Etap (PL)** | Magistrale |
| **Status** | Ready |
| **Parts focus** | `gyro-module` |

## Podgląd komponentów

| <img src="../../../inventory/images/gyro-module.jpg" width="110" alt="gyro-module" /> |
|:---:|
| `gyro-module` |

## Cel

Zrozumieć, jak 6-osiowy czujnik MEMS IMU (`gyro-module`, klasa GY-521 / MPU6050) mierzy zarówno **3-osiowe przyspieszenie liniowe** (`Ax, Ay, Az` — w tym grawitację Ziemi 1 g!), jak i **3-osiową prędkość kątową** (`Gx, Gy, Gz` w °/s) po magistrali I2C (`0x68`), obliczyć kąty przechyłu **Pitch i Roll** w czystym `Wire.h` oraz zapalać LED alarmową (`D8`) po przechyleniu powyżej ±25° na Arduino Uno.

## Kryteria sukcesu

- [ ] Sprawdzasz obecność 5-nóżkowego stabilizatora 3,3 V przy `VCC` na płytce `gyro-module` przed podaniem 5 V (gołe układy 3,3 V wymagają zasilania 3,3 V!).
- [ ] Rozumiesz różnicę między akcelerometrem (statyczny kąt przechyłu z grawitacji, czuły na drgania) a żyroskopem (prędkość obrotu °/s, płynny krótkoterminowo, ale z wolnym dryfem).
- [ ] Przechylenie `gyro-module` ponad ±25° zapala LED na `D8` i wypisuje na żywo kąty `Pitch` oraz `Roll` w Serial Monitorze (bez zewnętrznych bibliotek!).

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/gyro-module.jpg" width="48" alt="gyro-module" /> | 1 | 6-osiowy moduł żyroskopu + akcelerometru (GY-521 / MPU6050) | `gyro-module` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Dioda LED 5 mm + rezystor 220 Ω *(alarm przechyłu)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [20 — Wyświetlacze LCD 1602 i OLED 128×32 na magistrali I2C](20-lcd1602-and-oled-i2c.md)

## Pojęcia

### Budowa `gyro-module` (MPU6050 / GY-521)
- **8 pinów na listwie:**
  - **`VCC` / `GND`:** zasilanie (GY-521 ma wbudowany stabilizator 3,3 V → podepnij do `5V`, by LDO miało zapas; bez stabilizatora używaj wyłącznie `3.3V`!).
  - **`SDA` / `SCL`:** dane (`A4`) i zegar (`A5`) I2C — może dzielić dokładnie te same piny z `lcd1602-i2c` (`0x27`) lub `lcd128x32-i2c` (`0x3C`) bez żadnego konfliktu!
  - **`AD0`:** wybór adresu I2C: `LOW`/wolny = **`0x68`** (domyślnie), `HIGH` = **`0x69`** (pozwala podłączyć dwa moduły na jednej magistrali!).
  - `XDA`, `XCL`, `INT`: pomocnicza magistrala i przerwanie (pozostaw niepodłączone).
- **Rejestr wybudzenia (`0x6B`):** MPU6050 po włączeniu zasilania jest w **trybie uśpienia**! Najpierw musisz zapisać `0x00` do rejestru `0x6B` (`PWR_MGMT_1`), dopiero potem odczytywać dane (`0x3B..0x48`).
- **Grawitacja jako poziomica:** na płaskim stole `Az ≈ +16384` (+1,0 g), a `Ax ≈ 0`, `Ay ≈ 0`. Przechylenie przenosi składową grawitacji na `Ax`/`Ay`, co pozwala obliczyć kąt funkcją `atan2()`!

## Okablowanie

![Schemat: 6-osiowy żyroskop MPU6050 po I2C A4/A5 z diodą przechyłu na D8](../images/wiring/26-gyro-mpu6050-i2c.jpg)

| Arduino Uno | `gyro-module` (GY-521) | Uwagi |
|-------------|------------------------|-------|
| `5V` *(sprawdź LDO na PCB!)* | `VCC` | Użyj `3.3V`, jeśli brak stabilizatora |
| `GND` | `GND` | Wspólna masa |
| `A4` (SDA) | `SDA` | Dane I2C |
| `A5` (SCL) | `SCL` | Zegar I2C |
| `GND` *(opcja)* | `AD0` | Wymusza adres `0x68` |
| `D8` | `220 Ω` → anoda LED → `GND` | Świeci przy `|pitch| > 25°` lub `|roll| > 25°` |

## Schemat ideowy

![Schemat ideowy — Lekcja 26 — 6-osiowy żyroskop i akcelerometr MPU6050 (I2C)](../images/schematics/pl/26-gyro-mpu6050-i2c.png)

## Minimalny szkic (bez bibliotek zewnętrznych — czyste `Wire.h`)

```cpp
// Lesson 26 - MPU6050 (gyro-module) over I2C (0x68) + Tilt Alert LED on D8
#include <Wire.h>
#include <math.h>

constexpr uint8_t MPU_ADDR = 0x68;
constexpr uint8_t LED_PIN  = 8;

void setup() {
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);
  Wire.begin();

  // Wake MPU6050 out of default sleep mode (PWR_MGMT_1 = 0x6B -> 0)
  Wire.beginTransmission(MPU_ADDR);
  Wire.write(0x6B);
  Wire.write(0x00);
  if (Wire.endTransmission() != 0) {
    Serial.println("ERROR: MPU6050 not found at 0x68! Check A4/A5 & VCC.");
  }
}

void loop() {
  // Burst-read 14 bytes starting at ACCEL_XOUT_H (0x3B)
  Wire.beginTransmission(MPU_ADDR);
  Wire.write(0x3B);
  Wire.endTransmission(false);
  Wire.requestFrom(MPU_ADDR, (uint8_t)14, (uint8_t)true);

  if (Wire.available() == 14) {
    int16_t ax = (Wire.read() << 8) | Wire.read();
    int16_t ay = (Wire.read() << 8) | Wire.read();
    int16_t az = (Wire.read() << 8) | Wire.read();
    int16_t rawTemp = (Wire.read() << 8) | Wire.read();
    int16_t gx = (Wire.read() << 8) | Wire.read();
    int16_t gy = (Wire.read() << 8) | Wire.read();
    int16_t gz = (Wire.read() << 8) | Wire.read();
    (void)rawTemp; (void)gx; (void)gy;

    float roll  = atan2((float)ay, (float)az) * 180.0f / PI;
    float pitch = atan2((float)-ax, sqrt((float)ay * ay + (float)az * az)) * 180.0f / PI;
    float yawRateDps = gz / 131.0f; // +-250 deg/s default scale

    bool tilted = (fabs(pitch) > 25.0f || fabs(roll) > 25.0f);
    digitalWrite(LED_PIN, tilted ? HIGH : LOW);

    Serial.print("Pitch="); Serial.print(pitch, 1);
    Serial.print(" deg | Roll="); Serial.print(roll, 1);
    Serial.print(" deg | YawRate="); Serial.print(yawRateDps, 1);
    Serial.println(" deg/s");
  }
  delay(150);
}
```

## Częste błędy

- **Wszystkie odczyty równe `0`:** brak wybudzenia rejestru `0x6B` lub zamienione `A4`/`A5`.
- **Oczekiwanie kompasu (`Yaw` względem północy):** MPU6050 **nie ma magnetometru** — z `gz` zmierzysz krótkie obroty (np. skręt robota o 90°), ale w ciągu minut kąt zacznie dryfować!
- **Ruszanie modułem podczas kalibracji zera żyroskopu:** przy pomiarze offsetu trzymaj moduł nieruchomo na stole.

## Weryfikacja

1. Połóż `gyro-module` płasko na stole → `Pitch` i `Roll` bliskie `0.0°`, LED `D8` zgaszona.
2. Przechyl w przód lub na bok powyżej `25°` → kąty rosną zgodnie z ruchem i zapala się LED `D8`!
3. Obróć płytkę płasko na biurku → `YawRate` pokazuje wyraźne impulsy °/s.

## Dalej

1. [27 — Czytnik RFID RC522 i moduł karty SD na magistrali SPI](27-rfid-rc522-and-sd-card-spi.md) — rygorystyczne 3,3 V i wybór urządzeń Chip Select!

---

**Dostępne też:** [English](../en/26-gyro-mpu6050-i2c.md)
