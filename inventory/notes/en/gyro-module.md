# MPU6050 (GY-521)

## Basic information

- Name: six-axis IMU module, accelerometer and gyroscope.
- Model: a GY-521-class board with an MPU6050.
- Type: sensor.
- Use: tilt, rotation, a simple level, fall detection.
- How it works: the module does not report an angle in degrees. It measures acceleration, including gravity, and angular velocity. You calculate the angle.
- Manufacturer: a GY-521-compatible module. The kits do not name a single brand.

## Technical specification

| Parameter | Value |
| --- | --- |
| Supply voltage | 3.3 V for the chip itself. On a GY-521, VCC often goes through a regulator and accepts 5 V. Check that the board has an LDO |
| Current draw | typically about 3.5 mA after wake-up |
| Accelerometer | ±2 g by default, 16384 counts per 1 g |
| Gyroscope | ±250 °/s by default, 131 counts per 1 °/s |
| Interface | I2C, address 0x68 when AD0 is grounded, 0x69 when AD0 is HIGH |
| Data registers | 14 bytes from 0x3B: acceleration, temperature, gyroscope |

## Construction and pinout

![GY-521 pinout: VCC, GND, SCL, SDA, AD0, INT](../images/gyro-module-pinout.svg)

The header is one row along the edge. VCC, GND, SCL, SDA, XDA, XCL, AD0, and INT are printed beside the pins. XDA and XCL are for an external magnetometer and stay open in this kit. INT can stay open until you use the interrupt.

| Pin | Where to find it | Function |
| --- | --- | --- |
| VCC | labeled VCC | supply. 5 V only when the board has a regulator |
| GND | labeled GND | common ground |
| SCL | labeled SCL | I2C clock, A5 on an Uno |
| SDA | labeled SDA | I2C data, A4 on an Uno |
| AD0 | labeled AD0 | address select. Ground or open gives 0x68 |
| INT | labeled INT | interrupt output, optional |

## How it works, step by step

1. After power-up the MPU6050 is asleep. Writing `0x00` to register `0x6B` (`PWR_MGMT_1`) wakes it.
2. Reading 14 bytes from register `0x3B` returns Ax, Ay, Az, temperature, and Gx, Gy, Gz as signed 16-bit numbers.
3. At rest one accelerometer axis reads about 1 g. That is the direction of up, not motion.
4. You calculate tilt from the accelerometer. You add the gyroscope only when the angle has to follow fast motion.

## Formulas

At the default range, `g = raw / 16384`. The angle about the lateral axis, in degrees:

`pitch = atan2(-ax, sqrt(ay * ay + az * az)) * 180 / pi`

`roll` is the same with `ax` and `ay` swapped. This is the angle against gravity. In free fall the accelerometer reads zero and the formula stops meaning anything.

## Wiring

![Uno: A4 to SDA, A5 to SCL](../images/gyro-module-wiring.svg)

On an Uno, SDA is A4 and SCL is A5. On an ESP32 the default I2C pins are GPIO21 (SDA) and GPIO22 (SCL), and the supply comes from 3V3. AD0 to ground locks the address at 0x68.

| Arduino Uno | MPU6050 (GY-521) | Notes |
| --- | --- | --- |
| 5V albo 3.3V | VCC | 3.3V when the board has no LDO |
| GND | GND | common ground |
| A4 | SDA | I2C data |
| A5 | SCL | I2C clock |
| GND | AD0 | address 0x68 |

Wiring and schematic: [lesson 26](/en/components/26-gyro-mpu6050-i2c/).

## Sample code

The interface is I2C. A library is not required. `Wire` is enough. Register `0x75` (`WHO_AM_I`) should return `0x68`.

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

The printout is an angle in degrees, not a raw count. A value near 0 means the X axis is level. No answer at `0x68` means the wrong address, a missing ground, or a chip that is still asleep.

## Limitations and problems

- The accelerometer alone shakes with vibration. A smooth angle needs averaging or the gyroscope.
- The gyroscope drifts. Integrating angular velocity without the accelerometer wanders after a few minutes.
- Two modules on one bus need different AD0 levels. Both at 0x68 collide.
- Putting 5 V on a board with no regulator destroys the MPU6050.

## Applications

- A level that lights an LED past 25°.
- Detecting that a robot has tipped over.
- Tilt control in a simple toy.

## Sources

- Lesson in this repository: [lesson 26](/en/components/26-gyro-mpu6050-i2c/).
