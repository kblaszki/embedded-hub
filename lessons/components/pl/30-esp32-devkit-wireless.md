# Lekcja 30 — ESP32 DevKit (Wi-Fi / BLE i ścisłe zasady logiki 3,3 V)

| Pole | Wartość |
|------|---------|
| **Stage** | Wireless |
| **Etap (PL)** | Bezprzewodowe |
| **Status** | Ready |
| **Parts focus** | `esp32-devkit` |

## Podgląd komponentów

| <img src="../../../inventory/images/esp32-devkit.jpg" width="110" alt="esp32-devkit" /> |
|:---:|
| `esp32-devkit` |

## Cel

Poznać wszystkie kluczowe różnice elektryczne i architektoniczne między 5-woltowym `arduino-uno-r3` a dwurdzeniowym **`esp32-devkit`** 240 MHz — rygorystyczną **tolerancję 3,3 V na GPIO**, piny rozruchowe (strapping pins), **ADC1 vs ADC2** podczas pracy Wi-Fi oraz dzielnik 1 kΩ + 2 kΩ dla czujników 5 V — i uruchomić własny **serwer WWW w trybie Wi-Fi Access Point**, który przełącza niebieską diodę na `GPIO23` prosto z przeglądarki w telefonie (bez hasła do domowego routera!).

## Kryteria sukcesu

- [ ] **NIGDY** nie podłączasz wyjścia 5 V (np. `ECHO` z `ultrasonic-hcsr04` lub `TX` z Uno) bezpośrednio do GPIO ESP32 — zawsze obniżasz 5 V do 3,3 V dzielnikiem `1 kΩ + 2 kΩ` (z trzech `resistor-1k`!).
- [ ] Wiesz, które piny ESP32 są **bezpieczne ogólnego użytku** (`GPIO16–19, 21–23, 25–27, 32–33`), które są **tylko wejściami ADC1** (`GPIO34, 35, 36, 39`), a których **pinów startowych** (`GPIO0, 2, 12, 15`) nie wolno wymuszać z zewnątrz.
- [ ] Telefon łączy się z siecią `ESP32-Lab`, otwiera `http://192.168.4.1` i na żywo włącza/wyłącza niebieską LED na `GPIO23`!

## Części

| Podgląd | Ilość | Nazwa | `parts.yaml` id |
|---------|---------|---------|-------------------|
| <img src="../../../inventory/images/esp32-devkit.jpg" width="48" alt="esp32-devkit" /> | 1 | Płytka ESP32 DevKit (USB-C lub Micro-USB) | `esp32-devkit` |
| <img src="../../../inventory/images/led-5mm-blue.jpg" width="48" alt="led-5mm-blue" /> <img src="../../../inventory/images/resistor-220.jpg" width="48" alt="resistor-220" /> | 1 | Niebieska LED 5 mm + rezystor 220 Ω | `led-5mm-blue`, `resistor-220` |
| <img src="../../../inventory/images/resistor-1k.jpg" width="48" alt="resistor-1k" /> | 3 | *(Do dzielnika dla czujników 5 V)* Rezystory 1 kΩ *(1 kΩ góra + 2× 1 kΩ = 2 kΩ dół)* | `resistor-1k` |
| <img src="../../../inventory/images/breadboard.jpg" width="48" alt="breadboard" /> <img src="../../../inventory/images/jumper-wires.jpg" width="48" alt="jumper-wires" /> | 1 | Płytka stykowa *(uwaga: ESP32 jest szeroki — wepnij okrakiem na dwóch płytkach lub przy krawędzi!)* + przewody | `breadboard`, `jumper-wires` |

## Wymagania wstępne

- [01 — Płytka stykowa, LED i rezystor](01-breadboard-led-resistor.md)
- [04 — Płytki zasilające i przetwornice buck](04-power-boards-and-buck.md)

## Pojęcia

### Porównanie Arduino Uno vs `esp32-devkit`

| Parametr | `arduino-uno-r3` (ATmega328P) | `esp32-devkit` (ESP-WROOM-32) |
|----------|-------------------------------|-------------------------------|
| Procesor i pamięć | 16 MHz 8-bit · 2 KB RAM · 32 KB Flash | **240 MHz 2-rdz. 32-bit · 520 KB RAM · 4 MB Flash** |
| Łączność | Brak | **Wbudowane Wi-Fi 2,4 GHz + Bluetooth / BLE** |
| Poziom logiki | **5 V** | **ŚCIŚLE 3,3 V (NIE toleruje 5 V!)** |
| Przetwornik ADC | 10-bit (`0–1023`, 0–5 V) | **12-bit (`0–4095`, 0–3,3 V)** |
| Bezpieczny prąd GPIO | 20 mA | **12 mA** (maks. 40 mA!) |

### 4 Żelazne zasady pinów ESP32
1. **Konwersja 5 V → 3,3 V (dla czujników 5 V):** połącz `Wyjście 5V → 1 kΩ → GPIO ESP32 → 2 kΩ (dwa 1k szeregowo) → GND`. Daje to \( 5\,\text{V} \times \frac{2}{1+2} = 3{,}33\,\text{V} \) — całkowicie bezpiecznie! *(Dokładnie tak możesz też podpiąć `TX` Arduino Uno do `RX2` (`GPIO16`) ESP32, aby dodać Wi-Fi do dowolnego układu z Uno!)*
2. **ADC1 vs ADC2:** gdy działa Wi-Fi, **piny ADC2 (`GPIO0, 2, 4, 12–15, 25–27`) NIE obsługują `analogRead()`!** Czujniki analogowe wpinaj zawsze w **ADC1 (`GPIO32, 33, 34, 35, 36, 39`)**.
3. **Piny tylko wejściowe (`GPIO34, 35, 36, 39`):** świetne do pomiarów, ale **nie mogą być wyjściami** i **nie mają wewnętrznego `INPUT_PULLUP`**!
4. **Piny startowe / Strapping (`GPIO0, 2, 12, 15`):** odczytywane podczas startu — nie podpinaj tam czujników podciągających stan (szczególnie **`GPIO12`** — stan `HIGH` przy starcie zmienia napięcie Flash i zawiesza start!).
5. **Domyślne I2C i SPI:** I2C = `GPIO21` (`SDA`) i `GPIO22` (`SCL`); VSPI = `GPIO18` (`SCK`), `GPIO19` (`MISO`), `GPIO23` (`MOSI`), `GPIO5` (`CS`).

## Okablowanie

![Schemat: ESP32 DevKit (GPIO23 LED, GPIO21/22 I2C, GPIO34 ADC1 oraz dzielnik 1k/2k dla czujników 5 V)](../images/wiring/30-esp32-devkit-wireless.svg)

| Pin `esp32-devkit` | Element / Rola | Uwagi |
|--------------------|----------------|-------|
| `GPIO23` (3,3 V) | `220 Ω` → anoda `led-5mm-blue` → `GND` | LED sterowana z WWW (~5 mA) |
| `GND` | Katoda LED + `GND` czujników | Wspólna masa |
| `3V3` | Zasilanie czujników 3,3 V (`rfid-rc522`, OLED, GY-521) | Nigdy nie podawaj tu 5 V! |
| `GPIO21` / `GPIO22` | I2C `SDA` / `SCL` (3,3 V!) | Natywnie z SSD1306 i MPU6050 |
| `GPIO34` *(tylko IN)* | Wejście analogowe ADC1 (maks. `3,3 V`) | Działa nawet przy włączonym Wi-Fi! |
| *(Wyjście czujnika 5 V)* | `1 kΩ` → GPIO ESP32 → `2 kΩ` → `GND` | Bezpiecznie obniża 5 V do 3,3 V |

## Schemat ideowy

![Schemat ideowy — Lekcja 30 — ESP32 DevKit (Wi-Fi / BLE i ścisłe zasady logiki 3,3 V)](../images/schematics/pl/30-esp32-devkit-wireless.png)

## Minimalny szkic (serwer WWW na ESP32 Wi-Fi AP → LED na `GPIO23`)

> **Konfiguracja Arduino IDE (raz):** w *Preferencje → Dodatkowe adresy URL menedżera płytek* dodaj `https://espressif.github.io/arduino-esp32/package_esp32_index.json`, zainstaluj **esp32 by Espressif Systems** w Boards Manager i wybierz **ESP32 Dev Module**. *(Jeśli wgrywanie stoi na `Connecting...`, przytrzymaj przycisk `BOOT` na ESP32 przez 1 sekundę!)*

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

## Częste błędy

- **Podłączenie sygnału 5 V prosto do GPIO ESP32:** natychmiast uszkadza wejście — zasilaj czujniki z 3,3 V lub wstaw dzielnik `1 kΩ + 2 kΩ`!
- **Otwarcie Serial Monitora na `9600` zamiast `115200`:** ESP32 komunikuje się natywnie na `115200`.
- **Kabel USB tylko do ładowania:** płytka nie pojawi się jako port szeregowy — użyj kabla z liniami danych!
- **`analogRead()` na `GPIO25`/`GPIO26` przy włączonym Wi-Fi:** ADC2 jest zajęte przez radio Wi-Fi — przełóż przewód na `GPIO32–39` (ADC1)!

## Weryfikacja

1. Otwórz Serial Monitor na **115200 baud** → wyświetla `http://192.168.4.1`.
2. Połącz się telefonem lub laptopem z siecią Wi-Fi `ESP32-Lab` (`12345678`) i wejdź na `http://192.168.4.1`.
3. Klikaj **ON** i **OFF** → niebieska LED na `GPIO23` natychmiast reaguje!

## Dalej

Ukończyłeś cały 30-lekcyjny katalog opanowywania komponentów! Łącz teraz czujniki, wyświetlacze, napędy i Wi-Fi w swoich projektach w `projects/`, albo przejdź do 10-lekcyjnego kursu [Kit 03 — Robot 4WD](../../kit-03-4wd/pl/README.md) (włącznie z rozbudową robota o ESP32 w Lekcji 09!).

---

**Dostępne też:** [English](../en/30-esp32-devkit-wireless.md)
