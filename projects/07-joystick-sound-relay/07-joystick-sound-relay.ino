// Lessons 12–13: Joystick LED dimming or sound-triggered relay.
// Signal flow and modes: docs/overview.md
enum InputMode { Joystick, SoundRelay };
constexpr InputMode MODE = Joystick;

constexpr int JOY_X_PIN = A0;
constexpr int LED_PIN = 9;
constexpr int SOUND_PIN = A1;
constexpr int RELAY_PIN = 8;
constexpr int STATUS_LED_PIN = 13;

void setupJoystick() {
  pinMode(LED_PIN, OUTPUT);
}

void setupSoundRelay() {
  pinMode(SOUND_PIN, INPUT);
  pinMode(RELAY_PIN, OUTPUT);
  pinMode(STATUS_LED_PIN, OUTPUT);
}

void loopJoystick() {
  int brightness = map(analogRead(JOY_X_PIN), 0, 1023, 0, 255);
  analogWrite(LED_PIN, brightness);
}

void loopSoundRelay() {
  bool loud = analogRead(SOUND_PIN) > 512; // TODO: tune threshold / use digital out
  digitalWrite(RELAY_PIN, loud ? HIGH : LOW);
  digitalWrite(STATUS_LED_PIN, loud ? HIGH : LOW);
}

void setup() {
  if (MODE == Joystick) setupJoystick();
  else setupSoundRelay();
}

void loop() {
  if (MODE == Joystick) loopJoystick();
  else loopSoundRelay();
}
