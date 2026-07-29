// Lessons 10–11: Tilt alarm or HC-SR04 ultrasonic proximity buzzer.
// Signal flow and modes: docs/overview.md
enum AlarmMode { Tilt, Ultrasonic };
constexpr AlarmMode MODE = Tilt;

constexpr int TILT_PIN = 2;
constexpr int BUZZER_PIN = 12;
constexpr int TRIG_PIN = 7;
constexpr int ECHO_PIN = 6;
constexpr int DISTANCE_THRESHOLD_CM = 50;
constexpr unsigned long SONAR_SAMPLE_MS = 100;

long readDistanceCm() {
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  long durationUs = pulseIn(ECHO_PIN, HIGH, 30000);
  if (durationUs <= 0) {
    return 999;
  }
  return durationUs / 58;
}

void setupTilt() {
  pinMode(TILT_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
}

void setupUltrasonic() {
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
}

void loopTilt() {
  digitalWrite(BUZZER_PIN, digitalRead(TILT_PIN) == HIGH ? HIGH : LOW);
}

void loopUltrasonic() {
  bool alarm = readDistanceCm() < DISTANCE_THRESHOLD_CM;
  digitalWrite(BUZZER_PIN, alarm ? HIGH : LOW);
  delay(SONAR_SAMPLE_MS);
}

void setup() {
  if (MODE == Tilt) {
    setupTilt();
  } else {
    setupUltrasonic();
  }
}

void loop() {
  if (MODE == Tilt) {
    loopTilt();
  } else {
    loopUltrasonic();
  }
}
