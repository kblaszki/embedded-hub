// Lesson 19: IR remote controls stepper motor.
// Signal flow and pin map: docs/overview.md, docs/wiring.md
#include <IRremote.hpp>
#include <Stepper.h>

constexpr int IR_PIN = 3;
constexpr int STEPPER_PINS[4] = {4, 5, 6, 7};
constexpr int STEPS_PER_REV = 2048;
constexpr int STEPS_PER_COMMAND = 128;
constexpr int STEPPER_SPEED_RPM = 10;

Stepper stepper(STEPS_PER_REV, STEPPER_PINS[0], STEPPER_PINS[1], STEPPER_PINS[2],
                STEPPER_PINS[3]);

void setup() {
  Serial.begin(9600);
  stepper.setSpeed(STEPPER_SPEED_RPM);
  IrReceiver.begin(IR_PIN, ENABLE_LED_FEEDBACK);
}

void loop() {
  if (!IrReceiver.decode()) {
    return;
  }

  uint8_t command = IrReceiver.decodedIRData.command;
  Serial.print(F("IR command: 0x"));
  Serial.println(command, HEX);

  switch (command) {
    case 0x45:
      stepper.step(STEPS_PER_COMMAND);
      break;
    case 0x46:
      stepper.step(-STEPS_PER_COMMAND);
      break;
    default:
      stepper.step(STEPS_PER_COMMAND / 2);
      break;
  }

  IrReceiver.resume();
}
