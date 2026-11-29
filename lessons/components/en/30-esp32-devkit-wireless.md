# Lesson 30 — ESP32 DevKit (Wi-Fi / BLE & Strict 3.3 V Architecture)

| Field | Value |
|-------|-------|
| **Stage** | Wireless |
| **Status** | Ready |
| **Parts focus** | `esp32-devkit` |

## Component visual preview

| <img src="../../../inventory/images/esp32-devkit.jpg" width="110" alt="esp32-devkit" /> |
|:---:|
| `esp32-devkit` |

## Goal

Understand every critical electrical and architectural difference between your 5 V `arduino-uno-r3` and your dual-core 240 MHz **`esp32-devkit`** — strict **3.3 V GPIO tolerance**, strapping pins to avoid, **ADC1 vs ADC2** when Wi-Fi is active, and 1 kΩ + 2 kΩ level shifting for 5 V sensors — and launch a standalone **Wi-Fi Access Point web server** that toggles a blue LED on `GPIO23` right from your phone browser (no home Wi-Fi password needed!).

## Success criteria

- [ ] You **NEVER** connect a 5 V output signal (like `ultrasonic-hcsr04` `ECHO` or Uno `TX`) directly to an ESP32 GPIO — you always step 5 V down to 3.3 V with a `1 kΩ + 2 kΩ` voltage divider (made from three `resistor-1k` parts!).
- [ ] You know which ESP32 pins are **safe general GPIOs** (`GPIO16–19, 21–23, 25–27, 32–33`), which are **input-only ADC1** (`GPIO34, 35, 36, 39`), and which are **boot strapping pins** (`GPIO0, 2, 12, 15`) to avoid pulling externally.
- [ ] Your phone connects to the `ESP32-Lab` Wi-Fi network, opens `http://192.168.4.1`, and toggles the blue LED on `GPIO23` live!

## Parts

| Preview | Qty | Name | `parts.yaml` id |
|---------|-------|--------|-------------------|
| <img src="../../../inventory/images/esp32-devkit.jpg" width="48" alt="esp32-devkit" /> | 1 | ESP32 DevKit (30/38-pin USB-C or Micro-USB board) | `esp32-devkit` |
| <img src="../../../inventory/images/led-5mm-blue.jpg" width="48" alt="led-5mm-blue" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Blue 5 mm LED + 220 Ω resistor | `led-5mm-blue`, `resistor-220` |
| <img src="../../../inventory/images/resistor-1k.jpg" width="48" alt="resistor-1k" /> | 3 | *(For 5 V sensor level-shifting demo)* 1 kΩ resistors *(1 kΩ top + 2× 1 kΩ = 2 kΩ bottom)* | `resistor-1k` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Breadboard *(note: ESP32 is wide — straddle across two breadboards or align along one edge!)* + jumper wires | `breadboard`, `jumper-wires` |

## Prerequisites

- [01 — Breadboard, LED & resistor](01-breadboard-led-resistor.md)
- [04 — Power boards & buck converters](04-power-boards-and-buck.md)

## Concepts

### Arduino Uno vs `esp32-devkit` at a glance

| Spec | `arduino-uno-r3` (ATmega328P) | `esp32-devkit` (ESP-WROOM-32) |
|------|-------------------------------|-------------------------------|
| CPU & RAM | 16 MHz 8-bit · 2 KB RAM · 32 KB Flash | **240 MHz dual-core 32-bit · 520 KB RAM · 4 MB Flash** |
| Wireless | None | **Built-in 2.4 GHz Wi-Fi + Bluetooth / BLE** |
| Logic voltage | **5 V** | **STRICTLY 3.3 V (NOT 5 V tolerant!)** |
| ADC resolution | 10-bit (`0–1023`, 0–5 V) | **12-bit (`0–4095`, 0–3.3 V)** |
| Max GPIO current | 20 mA safe | **12 mA safe** (never exceed 40 mA!) |

### The 4 Essential ESP32 Pin Rules
1. **3.3 V Level Shifting (5 V Sensor → ESP32 Input):** wire `5V Out → 1 kΩ → ESP32 GPIO → 2 kΩ (two 1k in series) → GND`. That gives \( 5\,\text{V} \times \frac{2}{1+2} = 3.33\,\text{V} \) — completely safe! *(You can even connect Uno `TX` → ESP32 `RX2` (`GPIO16`) this way to give any Arduino Uno project Wi-Fi!)*
2. **ADC1 vs ADC2:** whenever Wi-Fi is ON, **ADC2 pins (`GPIO0, 2, 4, 12–15, 25–27`) CANNOT read analog inputs!** Always wire potentiometers/LDRs/sensors to **ADC1 (`GPIO32, 33, 34, 35, 36, 39`)**.
3. **Input-Only Pins (`GPIO34, 35, 36, 39`):** great for analog/digital inputs, but have **no output drivers** and **no internal `INPUT_PULLUP`**!
4. **Strapping Pins (`GPIO0, 2, 12, 15`):** sampled at boot to decide flash voltage & boot mode — leave them free of external pull-ups/sensors (especially **`GPIO12`** — pulling it `HIGH` at boot breaks flash voltage and causes boot loops!).
5. **Default I2C & SPI:** I2C = `GPIO21` (`SDA`) & `GPIO22` (`SCL`); VSPI = `GPIO18` (`SCK`), `GPIO19` (`MISO`), `GPIO23` (`MOSI`), `GPIO5` (`CS`).

## Wiring

![ESP32 DevKit 3.3 V GPIO, I2C, ADC1 & 1k/2k 5 V Level-Shifter Schematic](../images/wiring/30-esp32-devkit-wireless.jpg)

| `esp32-devkit` Pin | Component / Role | Notes |
|--------------------|------------------|-------|
| `GPIO23` (3.3 V) | `220 Ω` → `led-5mm-blue` anode → `GND` | Web-controlled LED (~5 mA) |
| `GND` | LED cathode + sensor `GND` | Common ground |
| `3V3` | Power for 3.3 V sensors (`rfid-rc522`, OLED, GY-521) | Never feed 5 V here! |
| `GPIO21` / `GPIO22` | I2C `SDA` / `SCL` (3.3 V!) | Works natively with SSD1306 & MPU6050 |
| `GPIO34` *(input only)* | ADC1 analog input (`0–3.3 V` max) | Safe while Wi-Fi is active! |
| *(5 V sensor output)* | `1 kΩ` → ESP32 GPIO → `2 kΩ` → `GND` | Steps 5 V signal safely to 3.3 V |

## Electrical schematic

![Electrical schematic — Lesson 30 — ESP32 DevKit (Wi-Fi / BLE & Strict 3.3 V Architecture)](../images/schematics/30-esp32-devkit-wireless.png)

## Minimal sketch (ESP32 standalone Wi-Fi AP Web Server → LED on `GPIO23`)

> **Arduino IDE setup (once):** open *Preferences → Additional Boards Manager URLs*, add `https://espressif.github.io/arduino-esp32/package_esp32_index.json`, install **esp32 by Espressif Systems** in Boards Manager, and pick **ESP32 Dev Module**. *(If upload hangs at `Connecting...`, hold the `BOOT` button on the ESP32 for 1 second!)*

```cpp
// Lesson 30 - ESP32 DevKit standalone Wi-Fi Access Point + Web LED toggle on GPIO23
// Board: ESP32 Dev Module (Espressif Arduino Core)
#include <WiFi.h>
#include <WebServer.h>

constexpr uint8_t LED_PIN = 23;
const char* AP_SSID = "ESP32-Lab";
const char* AP_PASS = "12345678"; // Min 8 chars for WPA2

WebServer server(80);
bool ledOn = false;

void sendPage() {
  String html = "<!doctype html><html><body style='font-family:sans-serif;text-align:center;margin-top:40px'>";
  html += "<h1>ESP32-Lab Control</h1><p>GPIO23 Blue LED is <b>";
  html += (ledOn ? "ON" : "OFF");
  html += "</b></p><p><a href='/on'><button style='font-size:22px;padding:12px 24px'>ON</button></a> ";
  html += "<a href='/off'><button style='font-size:22px;padding:12px 24px'>OFF</button></a></p></body></html>";
  server.send(200, "text/html", html);
}

void setup() {
  Serial.begin(115200); // ESP32 native baud rate is 115200!
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, LOW);

  WiFi.softAP(AP_SSID, AP_PASS);
  Serial.print("Connect phone to Wi-Fi '"); Serial.print(AP_SSID);
  Serial.print("' (pass: "); Serial.print(AP_PASS); Serial.println(")");
  Serial.print("Then open: http://"); Serial.println(WiFi.softAPIP());

  server.on("/",    sendPage);
  server.on("/on",  []() { ledOn = true;  digitalWrite(LED_PIN, HIGH); sendPage(); });
  server.on("/off", []() { ledOn = false; digitalWrite(LED_PIN, LOW);  sendPage(); });
  server.begin();
}

void loop() {
  server.handleClient();
}
```

## Common mistakes

- **Connecting a 5 V sensor directly to an ESP32 pin:** degrades or burns out the GPIO immediately — always power sensors at 3.3 V when possible, or use a `1 kΩ + 2 kΩ` divider!
- **Opening Serial Monitor at `9600` instead of `115200`:** ESP32 boot ROM prints at `115200` baud.
- **Using a charge-only USB cable:** ESP32 never shows up as a COM/ttyUSB port — swap to a verified **data** USB cable!
- **Calling `analogRead()` on `GPIO25`/`GPIO26` while Wi-Fi is ON:** ADC2 is locked by the Wi-Fi radio — move analog sensors to `GPIO32–39` (ADC1)!

## Verify

1. Open Serial Monitor at **115200 baud** → shows `http://192.168.4.1`.
2. Join Wi-Fi `ESP32-Lab` (`12345678`) on your phone or laptop and browse to `http://192.168.4.1`.
3. Tap **ON** and **OFF** → the blue LED on `GPIO23` toggles instantaneously!

## Next

You have completed the full 30-lesson Component Mastery catalog! Combine sensors, displays, actuators, and wireless control in your own numbered project under `projects/`, or dive into the 10-lesson [Kit 03 — 4WD Smart Robot Car](../../kit-03-4wd/en/README.md) course (including upgrading the robot to ESP32 in Lesson 09!).

---

**Also available in:** [Polski](../pl/30-esp32-devkit-wireless.md)
