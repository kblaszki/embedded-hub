# Lesson 20 — I2C Displays: LCD 1602 & OLED 128×32 (SSD1306)

| Field | Value |
|-------|-------|
| **Stage** | Displays |
| **Status** | Ready |
| **Parts focus** | `lcd1602-i2c`, `lcd128x32-i2c` |

## Component visual preview

| <img src="../../../inventory/images/lcd1602-i2c.jpg" width="110" alt="lcd1602-i2c" /> | <img src="../../../inventory/images/lcd128x32-i2c.jpg" width="110" alt="lcd128x32-i2c" /> |
|:---:|:---:|
| `lcd1602-i2c` | `lcd128x32-i2c` |

## Goal

Understand the **I2C 2-wire shared bus** (`A4 = SDA`, `A5 = SCL`), discover device addresses with a quick I2C scanner, adjust the blue contrast pot on `lcd1602-i2c`, check voltage requirements for `lcd128x32-i2c` (SSD1306 OLED), and print live sensor / uptime telemetry on Arduino Uno.

## Success criteria

- [ ] You understand how multiple I2C devices share the exact same **`A4` (SDA) and `A5` (SCL)** wires as long as their 7-bit hex addresses differ (`0x27`/`0x3F` for LCD, `0x3C` for OLED).
- [ ] You can fix the #1 `lcd1602-i2c` issue (blank or solid white blocks) by turning the **blue contrast potentiometer** on the rear PCF8574 backpack.
- [ ] Your LCD (or OLED) displays live uptime seconds cleanly without flickering.

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/arduino-uno-r3.jpg" width="48" alt="arduino-uno-r3" /> | 1 | Arduino Uno R3 | `arduino-uno-r3` |
| <img src="../../../inventory/images/lcd1602-i2c.jpg" width="48" alt="lcd1602-i2c" /> | 1 | LCD 1602 character display with I2C backpack (`0x27` or `0x3F`) | `lcd1602-i2c` |
| <img src="../../../inventory/images/lcd128x32-i2c.jpg" width="48" alt="lcd128x32-i2c" /> | 1 | *(Optional / Alternative)* 0.91" 128×32 I2C OLED display (`0x3C`) | `lcd128x32-i2c` |
| <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 4 | Jumper wires | `jumper-wires` |

## Prerequisites

- [02 — Digital output blink](02-digital-output-blink.md)

## Concepts

### Comparing your two I2C displays

| Feature | `lcd1602-i2c` (HD44780 + PCF8574) | `lcd128x32-i2c` (SSD1306 OLED) |
|---------|-----------------------------------|--------------------------------|
| Power `VCC` | **5 V** (required for LCD contrast & backlight!) | **3.3 V** *(check PCB — most boards have a 3.3 V regulator accepting 3.3–5 V, but 3.3 V is always safe!)* |
| Typical I2C address | **`0x27`** (sometimes `0x3F`) | **`0x3C`** (rarely `0x3D`) |
| Resolution | 16 columns × 2 rows of characters | 128 × 32 self-lit pixels (graphics + fonts!) |
| Arduino Library | `LiquidCrystal I2C` (by Frank de Brabander) | `Adafruit SSD1306` + `Adafruit GFX` |
| Special hardware tip | **Blue contrast trimpot** + backlight jumper on rear! | Uses **512 B of Uno RAM** for frame buffer (don't waste RAM on `String`!). |

- **What is I2C?** Two open-drain lines: **`SDA`** (Serial Data, `A4` on Uno) and **`SCL`** (Serial Clock, `A5` on Uno). Uno acts as the bus controller, addressing each module by its unique 7-bit hex ID — so you can wire `lcd1602-i2c` (`0x27`), `lcd128x32-i2c` (`0x3C`), and `gyro-module` (`0x68`) to the exact same `A4`/`A5` pins simultaneously!

## Wiring

![I2C LCD 1602 and OLED 128x32 Shared Bus Wiring Schematic](../images/wiring/20-lcd1602-and-oled-i2c.jpg)

| Arduino Uno | `lcd1602-i2c` | `lcd128x32-i2c` (OLED) | Notes |
|-------------|---------------|------------------------|-------|
| `5V` | `VCC` | — | LCD requires 5 V |
| `3.3V` | — | `VCC` | Safest for OLED (`3.3–5 V` if LDO onboard) |
| `GND` | `GND` | `GND` | Shared ground |
| `A4` (or `SDA`) | `SDA` | `SDA` | I2C Data |
| `A5` (or `SCL`) | `SCL` | `SCL` | I2C Clock |

## Electrical schematic

![Electrical schematic — Lesson 20 — I2C Displays: LCD 1602 & OLED 128×32 (SSD1306)](../images/schematics/20-lcd1602-and-oled-i2c.png)

## Minimal sketch (auto-scans I2C + drives `lcd1602-i2c`)

```cpp
// Lesson 20 - I2C bus scanner + live uptime counter on lcd1602-i2c
// Install via Library Manager: "LiquidCrystal I2C" by Frank de Brabander
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Change to 0x3F if the Serial I2C scanner reports 0x3F instead of 0x27!
LiquidCrystal_I2C lcd(0x27, 16, 2);

void scanI2C() {
  Serial.println("Scanning I2C bus (A4=SDA, A5=SCL)...");
  for (uint8_t addr = 1; addr < 127; addr++) {
    Wire.beginTransmission(addr);
    if (Wire.endTransmission() == 0) {
      Serial.print("  Found device at 0x");
      Serial.println(addr, HEX);
    }
  }
}

void setup() {
  Serial.begin(9600);
  Wire.begin();
  scanI2C();

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0, 0);
  lcd.print("Embedded Hub I2C");
}

void loop() {
  lcd.setCursor(0, 1);
  lcd.print("Uptime: ");
  lcd.print(millis() / 1000);
  lcd.print(" s   "); // Trailing spaces erase old digits without flicker!
  delay(250);
}
```

> **Quick note for `lcd128x32-i2c` (SSD1306):** install `Adafruit SSD1306` + `Adafruit GFX`, call `display.begin(SSD1306_SWITCHCAPVCC, 0x3C)`, draw text with `display.print(...)`, and ALWAYS call **`display.display()`** at the end to push the buffer to the screen!

## Common mistakes

- **Screen lights up with solid blocks or looks blank on `lcd1602-i2c`:** grab a small screwdriver and slowly twist the **blue contrast potentiometer** on the back until crisp letters appear!
- **Wrong I2C address (`0x27` vs `0x3F`):** open Serial Monitor at 9600 baud right after reset — the built-in `scanI2C()` prints the exact hex address found!
- **Swapped `SDA` (`A4`) and `SCL` (`A5`):** scanner finds 0 devices.
- **Calling `lcd.clear()` every loop:** makes the LCD visibly flicker — instead overwrite with trailing spaces (`"   "`).

## Verify

1. Serial Monitor prints `Found device at 0x27` (or `0x3F` / `0x3C`).
2. `lcd1602-i2c` shows `Embedded Hub I2C` on line 1 and a smooth ticking `Uptime: N s` counter on line 2.

## Next

1. [21 — Light (LDR), flame & sound sensors](21-light-flame-and-sound-sensors.md) — environmental analog & threshold sensing.

---

### See also

Optional: [projects/08-lcd-sensors](../../../projects/08-lcd-sensors/).

---

**Also available in:** [Polski](../pl/20-lcd1602-and-oled-i2c.md)
