// Lesson 20: RFID RC522 sets servo angle by tag UID.
// Signal flow and SPI pin map: docs/overview.md, docs/wiring.md
#include <SPI.h>
#include <MFRC522.h>
#include <Servo.h>

constexpr int SERVO_PIN = 9;
constexpr int SS_PIN = 10;
constexpr int RST_PIN = 8;

MFRC522 mfrc522(SS_PIN, RST_PIN);
Servo gateServo;

int angleForUidByte(byte uidByte) {
  return map(uidByte, 0, 255, 15, 165);
}

void setup() {
  Serial.begin(9600);
  gateServo.attach(SERVO_PIN);
  SPI.begin();
  mfrc522.PCD_Init();
  Serial.println(F("Present RFID tag..."));
}

void loop() {
  if (!mfrc522.PICC_IsNewCardPresent()) {
    return;
  }
  if (!mfrc522.PICC_ReadCardSerial()) {
    return;
  }

  byte uid0 = mfrc522.uid.uidByte[0];
  int angle = angleForUidByte(uid0);
  gateServo.write(angle);

  Serial.print(F("UID[0]=0x"));
  Serial.print(uid0, HEX);
  Serial.print(F(" -> servo "));
  Serial.println(angle);

  mfrc522.PICC_HaltA();
  delay(800);
}
