// Lesson 17: 4x4 keypad passcode + RGB feedback.
// Signal flow and pin map: docs/overview.md, docs/wiring.md
#include <Keypad.h>

const char SECRET_PIN[] = "1234";
const byte KEYPAD_ROWS = 4;
const byte KEYPAD_COLS = 4;

constexpr int RGB_R_PIN = 9;
constexpr int RGB_G_PIN = 10;
constexpr int RGB_B_PIN = 11;

char keys[KEYPAD_ROWS][KEYPAD_COLS] = {
  {'1', '2', '3', 'A'},
  {'4', '5', '6', 'B'},
  {'7', '8', '9', 'C'},
  {'*', '0', '#', 'D'},
};

byte rowPins[KEYPAD_ROWS] = {4, 5, 6, 7};
byte colPins[KEYPAD_COLS] = {2, 3, 8, 12};

Keypad keypad = Keypad(makeKeymap(keys), rowPins, colPins, KEYPAD_ROWS, KEYPAD_COLS);

char entered[5];
byte enteredLen = 0;

void showColor(bool granted) {
  if (granted) {
    analogWrite(RGB_R_PIN, 0);
    analogWrite(RGB_G_PIN, 255);
    analogWrite(RGB_B_PIN, 0);
  } else {
    analogWrite(RGB_R_PIN, 255);
    analogWrite(RGB_G_PIN, 0);
    analogWrite(RGB_B_PIN, 0);
  }
}

void clearColor() {
  analogWrite(RGB_R_PIN, 0);
  analogWrite(RGB_G_PIN, 0);
  analogWrite(RGB_B_PIN, 0);
}

void resetEntry() {
  enteredLen = 0;
  entered[0] = '\0';
}

void checkPin() {
  entered[enteredLen] = '\0';
  bool granted = strcmp(entered, SECRET_PIN) == 0;
  showColor(granted);
  Serial.println(granted ? "Access granted" : "Access denied");
  delay(1200);
  clearColor();
  resetEntry();
}

void setup() {
  Serial.begin(9600);
  pinMode(RGB_R_PIN, OUTPUT);
  pinMode(RGB_G_PIN, OUTPUT);
  pinMode(RGB_B_PIN, OUTPUT);
  clearColor();
  resetEntry();
}

void loop() {
  char key = keypad.getKey();
  if (key == NO_KEY) {
    return;
  }

  if (key == '#') {
    if (enteredLen > 0) {
      checkPin();
    }
    return;
  }

  if (key == '*') {
    resetEntry();
    clearColor();
    return;
  }

  if (enteredLen < KEYPAD_COLS) {
    entered[enteredLen++] = key;
    entered[enteredLen] = '\0';
    Serial.print("Entered: ");
    Serial.println(entered);
  }

  if (enteredLen >= KEYPAD_COLS) {
    checkPin();
  }
}
