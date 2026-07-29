// Lesson 18: RTC scheduled LED alarm (Wokwi: DS1307; kit may use DS1302).
// Signal flow and kit vs Wokwi: docs/overview.md, docs/wiring.md
#include <Wire.h>
#include <RTClib.h>

constexpr int ALARM_LED_PIN = 13;
constexpr int ALARM_HOUR = 12;
constexpr int ALARM_MINUTE = 0;
constexpr int ALARM_SECOND = 0;

RTC_DS1307 rtc;

bool alarmActive(const DateTime& now) {
  return now.hour() == ALARM_HOUR && now.minute() == ALARM_MINUTE &&
         now.second() == ALARM_SECOND;
}

void setup() {
  pinMode(ALARM_LED_PIN, OUTPUT);
  Serial.begin(9600);

  if (!rtc.begin()) {
    Serial.println(F("RTC not found"));
    while (true) {
      delay(1000);
    }
  }

  if (!rtc.isrunning()) {
    rtc.adjust(DateTime(F(__DATE__), F(__TIME__)));
  }
}

void loop() {
  DateTime now = rtc.now();
  digitalWrite(ALARM_LED_PIN, alarmActive(now) ? HIGH : LOW);

  Serial.print(now.hour());
  Serial.print(':');
  Serial.print(now.minute());
  Serial.print(':');
  Serial.println(now.second());

  delay(500);
}
