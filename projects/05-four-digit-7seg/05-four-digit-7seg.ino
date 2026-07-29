// Lesson 9: 4-digit common-cathode display via 74HC595.
// Signal flow and multiplexing: docs/overview.md
constexpr int DATA_PIN = 8;
constexpr int LATCH_PIN = 9;
constexpr int CLOCK_PIN = 10;

constexpr int DIGIT_PINS[4] = {2, 3, 4, 5};
constexpr int DIGIT_COUNT = 4;

constexpr unsigned long MESSAGE_HOLD_MS = 3000;
constexpr unsigned long SCROLL_STEP_MS = 600;
constexpr unsigned int DIGIT_ON_US = 2500;

// 0bABCDEFGX — common-cathode segment map (LSBFIRST into 74HC595)
const byte SEGMENT_DIGITS[10] = {
  0b11111100, // 0
  0b01100000, // 1
  0b11011010, // 2
  0b11110010, // 3
  0b01100110, // 4
  0b10110110, // 5
  0b10111110, // 6
  0b11100000, // 7
  0b11111110, // 8
  0b11110110  // 9
};

const char* const MESSAGES[] = {"HALO", "0000", "EEEE"};
constexpr int MESSAGE_COUNT = 3;

void shiftRegisterWrite(byte value) {
  digitalWrite(LATCH_PIN, LOW);
  shiftOut(DATA_PIN, CLOCK_PIN, LSBFIRST, value);
  digitalWrite(LATCH_PIN, HIGH);
}

void setupDigitPins() {
  for (int i = 0; i < DIGIT_COUNT; i++) {
    pinMode(DIGIT_PINS[i], OUTPUT);
    digitalWrite(DIGIT_PINS[i], HIGH);
  }
}

void allDigitsOff() {
  for (int i = 0; i < DIGIT_COUNT; i++) {
    digitalWrite(DIGIT_PINS[i], HIGH);
  }
}

byte segmentForChar(char character) {
  if (character >= '0' && character <= '9') {
    return SEGMENT_DIGITS[character - '0'];
  }

  switch (character) {
    case 'A':
      return 0b11101110;
    case 'E':
      return 0b10011110;
    case 'H':
      return 0b01101110;
    case 'L':
      return 0b00011100;
    case 'O':
      return SEGMENT_DIGITS[0];
    default:
      return 0b00000000;
  }
}

void showDigit(int digitIndex, byte segmentPattern) {
  allDigitsOff();
  shiftRegisterWrite(segmentPattern);
  digitalWrite(DIGIT_PINS[digitIndex], LOW);
}

void multiplexFrame(const char* text) {
  for (int digit = 0; digit < DIGIT_COUNT; digit++) {
    showDigit(digit, segmentForChar(text[digit]));
    delayMicroseconds(DIGIT_ON_US);
  }
}

void scrollLeft(char* text) {
  char first = text[0];
  for (int i = 0; i < DIGIT_COUNT - 1; i++) {
    text[i] = text[i + 1];
  }
  text[DIGIT_COUNT - 1] = first;
}

void displayMessage(char* text, unsigned long holdMs) {
  unsigned long startedAt = millis();
  unsigned long lastScrollAt = startedAt;

  while (millis() - startedAt < holdMs) {
    multiplexFrame(text);

    if (millis() - lastScrollAt >= SCROLL_STEP_MS) {
      scrollLeft(text);
      lastScrollAt = millis();
    }
  }
}

void setup() {
  pinMode(DATA_PIN, OUTPUT);
  pinMode(LATCH_PIN, OUTPUT);
  pinMode(CLOCK_PIN, OUTPUT);
  setupDigitPins();
  allDigitsOff();
  shiftRegisterWrite(0);
}

void loop() {
  char buffer[DIGIT_COUNT + 1];

  for (int message = 0; message < MESSAGE_COUNT; message++) {
    for (int i = 0; i < DIGIT_COUNT; i++) {
      buffer[i] = MESSAGES[message][i];
    }
    buffer[DIGIT_COUNT] = '\0';
    displayMessage(buffer, MESSAGE_HOLD_MS);
  }
}
