# Lesson 26 — 6-Axis IMU: MPU6050 Gyroscope & Accelerometer (I2C)

| Field | Value |
|-------|-------|
| **Stage** | Buses |
| **Status** | Ready |
| **Parts focus** | `gyro-module` |

## Component visual preview

| <img src="../../../inventory/images/gyro-module.jpg" width="110" alt="gyro-module" /> |
|:---:|
| `gyro-module` |

## Goal

Understand how a 6-axis MEMS IMU (`gyro-module`, GY-521 / MPU6050 class) measures both **3-axis linear acceleration** (`Ax, Ay, Az` — including Earth's 1 g gravity vector!) and **3-axis angular velocity** (`Gx, Gy, Gz` in °/s) over I2C (`0x68`), calculate live **pitch & roll tilt angles** in pure `Wire.h`, and light a tilt-alarm LED (`D8`) whenever the board tilts past ±25° on Arduino Uno.

## Success criteria

- [ ] You check for the onboard 5-pin 3.3 V LDO regulator near `VCC` on `gyro-module` before powering from 5 V (bare 3.3 V chips must use 3.3 V!).
- [ ] You understand why an accelerometer measures **static tilt angle** (via gravity, noisy under vibration) while a gyroscope measures **rate of rotation** (°/s, smooth short-term, drifts over time).
- [ ] Tilting `gyro-module` past ±25° lights the `D8` alert LED and prints live `Pitch` & `Roll` degrees in Serial Monitor (zero external libraries required!).

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/gyro-module.jpg" width="48" alt="gyro-module" /> | 1 | 6-axis gyro + accelerometer module (GY-521 / MPU6050 class) | `gyro-module` |
| <img src="../../../inventory/images/led-5mm.jpg" width="48" alt="led-5mm" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | 5 mm LED + 220 Ω resistor *(tilt alert indicator)* | `led-5mm`, `resistor-220` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [20 — LCD 1602 & OLED 128×32 on I2C](20-lcd1602-and-oled-i2c.md)

## Concepts

### Inside `gyro-module` (MPU6050 / GY-521)
- **8 pins on header:**
  - **`VCC` / `GND`:** power (GY-521 has an onboard 3.3 V regulator → wire to `5V` so the LDO has headroom; if your module has NO regulator, wire strictly to `3.3V`!).
  - **`SDA` / `SCL`:** I2C data (`A4`) and clock (`A5`) — can share the exact same wires with `lcd1602-i2c` (`0x27`) or `lcd128x32-i2c` (`0x3C`) with zero conflict!
  - **`AD0`:** sets the I2C address: `LOW`/unconnected = **`0x68`** (default), `HIGH` = **`0x69`** (lets you attach two IMUs on one bus!).
  - `XDA`, `XCL`, `INT`: auxiliary sensor bus & interrupt pin (leave unconnected for standard reads).
- **Wake-up register (`0x6B`):** MPU6050 powers up in **SLEEP mode**! You must write `0x00` to register `0x6B` (`PWR_MGMT_1`) before reading acceleration & gyro registers (`0x3B..0x48`).
- **Gravity as a level gauge:** sitting flat on a desk, `Az ≈ +16384` (+1.0 g), while `Ax ≈ 0` and `Ay ≈ 0`. Tilting transfers gravity onto `Ax`/`Ay`, giving exact tilt via `atan2()`!

## Wiring

![MPU6050 6-Axis IMU I2C Wiring Schematic](../images/wiring/26-gyro-mpu6050-i2c.jpg)

| Arduino Uno | `gyro-module` (GY-521) | Notes |
|-------------|------------------------|-------|
| `5V` *(verify onboard LDO!)* | `VCC` | Use `3.3V` if no regulator IC on PCB |
| `GND` | `GND` | Shared ground |
| `A4` (SDA) | `SDA` | I2C Data |
| `A5` (SCL) | `SCL` | I2C Clock |
| `GND` *(optional)* | `AD0` | Forces address `0x68` (default pull-down) |
| `D8` | `220 Ω` → LED anode → `GND` | Lights when `|pitch| > 25°` or `|roll| > 25°` |

## Electrical schematic

![Electrical schematic — Lesson 26 — 6-Axis IMU: MPU6050 Gyroscope & Accelerometer (I2C)](../images/schematics/26-gyro-mpu6050-i2c.png)

## Minimal sketch (zero external libraries — raw `Wire.h` MPU6050 tilt gauge)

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

## Common mistakes

- **All readings stuck at `0`:** forgot to wake register `0x6B`, or swapped `A4`/`A5` (`SDA`/`SCL`).
- **Measuring absolute compass heading (`Yaw`):** MPU6050 has **no magnetometer** — you can integrate `gz` for short-term turns (e.g. turning a robot 90°), but yaw slowly drifts over minutes!
- **Leaving the board shaking during gyro calibration:** keep `gyro-module` flat and still for 1 s at boot if you later add zero-offset subtraction.

## Verify

1. Lay `gyro-module` flat on the desk → `Pitch` and `Roll` read near `0.0°`, `D8` LED stays OFF.
2. Tilt forward/sideways past `25°` → `Pitch`/`Roll` match the physical tilt and `D8` LED turns ON!
3. Spin the module flat on the table → `YawRate` spikes positive/negative in °/s.

## Next

1. [27 — RFID RC522 & SD card modules on the SPI bus](27-rfid-rc522-and-sd-card-spi.md) — strict 3.3 V safety and multi-device SPI chip select!

---

**Also available in:** [Polski](../pl/26-gyro-mpu6050-i2c.md)
