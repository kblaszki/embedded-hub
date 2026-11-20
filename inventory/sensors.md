# Sensors

See [parts.yaml](parts.yaml) → `sensors`. Kits: [kit-01-uno](kits/kit-01-uno.md), [kit-02-sensors](kits/kit-02-sensors.md), [kit-03-4wd](kits/kit-03-4wd.md), [kit-04-esp32](kits/kit-04-esp32.md).

| id | name | interface |
|----|------|-----------|
| ds18b20 | DS18B20 1-Wire | onewire |
| dht-temp-humidity | DHT temp / humidity | gpio |
| lm35 | LM35 analog temp | analog |
| pir-motion | PIR motion | gpio |
| soil-moisture | Soil moisture | analog |
| flame-sensor | Flame sensor module | analog |
| tilt-switch | Tilt / ball switch | gpio |
| temp-sensor-module | Temperature module (on PCB) | analog |
| water-sensor | Water / rain sensor | analog |
| joystick-xy | XY joystick | analog |
| gyro-module | Gyro / IMU (MPU6050 class) | i2c |
| pulse-sensor | Pulse / finger detection | analog |
| ultrasonic-hcsr04 | Ultrasonic HC-SR04 | gpio |
| line-tracker-module | IR line tracker (×3 in kit 03) | analog |
| hall-switch | Hall switch | gpio |
| hall-linear | Linear Hall | analog |
| hall-analog | Analog Hall | analog |
| hall-magnetic | Hall magnetic (digital) | gpio |
| obstacle-ir | Obstacle IR | gpio |
| knock-sensor | Knock / tap | gpio |
| impact-sensor | Impact / shock | gpio |
| vibration-switch | Vibration switch | gpio |
| optical-break | Optical slot break | gpio |
| touch-metal | Metal touch | gpio |
| mic-sensitivity | Microphone sensitivity | analog |

Also under **modules**: `photoresistor`, `ir-receiver`, `ir-transmitter`, `sound-sensor`, `sound-microphone`, `laser-module`, and related kit boards.
