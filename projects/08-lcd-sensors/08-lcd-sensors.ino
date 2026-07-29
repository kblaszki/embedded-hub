// Lessons 14–16: Rain %, DS18B20 temp, or DHT11 on I2C LCD.
// Signal flow and modes: docs/overview.md
#include <Wire.h>
#include <LiquidCrystal_I2C.h>
#include <OneWire.h>
#include <DallasTemperature.h>
#include <DHT.h>

enum LcdSensorMode { Rain, Ds18b20, Dht11 };
constexpr LcdSensorMode MODE = Rain;

constexpr int RAIN_PIN = A0;
constexpr int DS18B20_PIN = 2;
constexpr int DHT_PIN = 3;
constexpr int ALARM_LED_PIN = 13;
constexpr float TEMP_ALARM_C = 30.0f;
constexpr int LCD_ADDRESS = 0x27;

LiquidCrystal_I2C lcd(LCD_ADDRESS, 16, 2);
OneWire oneWire(DS18B20_PIN);
DallasTemperature ds18b20(&oneWire);
DHT dht11(DHT_PIN, DHT11);

void setupLcd() {
  lcd.init();
  lcd.backlight();
  lcd.clear();
}

void setupRain() {
  setupLcd();
}

void setupDs18b20() {
  setupLcd();
  ds18b20.begin();
  pinMode(ALARM_LED_PIN, OUTPUT);
}

void setupDht11() {
  setupLcd();
  dht11.begin();
}

void loopRain() {
  int moisture = analogRead(RAIN_PIN);
  int percent = map(moisture, 0, 1023, 100, 0);

  lcd.setCursor(0, 0);
  lcd.print("Rain sensor");
  lcd.setCursor(0, 1);
  lcd.print("Wet: ");
  lcd.print(percent);
  lcd.print("%    ");
  delay(500);
}

void loopDs18b20() {
  ds18b20.requestTemperatures();
  float tempC = ds18b20.getTempCByIndex(0);

  lcd.setCursor(0, 0);
  lcd.print("DS18B20 temp");
  lcd.setCursor(0, 1);
  lcd.print("T: ");
  lcd.print(tempC, 1);
  lcd.print(" C      ");

  digitalWrite(ALARM_LED_PIN, tempC >= TEMP_ALARM_C ? HIGH : LOW);
  delay(1000);
}

void loopDht11() {
  float humidity = dht11.readHumidity();
  float tempC = dht11.readTemperature();

  lcd.setCursor(0, 0);
  lcd.print("DHT11 reading");
  lcd.setCursor(0, 1);
  if (isnan(tempC) || isnan(humidity)) {
    lcd.print("Sensor error  ");
  } else {
    lcd.print(tempC, 1);
    lcd.print("C ");
    lcd.print(humidity, 0);
    lcd.print("%    ");
  }
  delay(2000);
}

void setup() {
  Serial.begin(9600);
  if (MODE == Rain) {
    setupRain();
  } else if (MODE == Ds18b20) {
    setupDs18b20();
  } else {
    setupDht11();
  }
}

void loop() {
  if (MODE == Rain) {
    loopRain();
  } else if (MODE == Ds18b20) {
    loopDs18b20();
  } else {
    loopDht11();
  }
}
