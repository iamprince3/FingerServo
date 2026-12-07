#include <Arduino.h>
#include <Servo.h>

Servo servo;

void setup() {
    Serial.begin(115200);
    servo.attach(D1);
    servo.write(0);
}

void loop() {
    if (Serial.available()) {
        int angle = Serial.parseInt();

        if (angle >= 0 && angle <= 180) {
            servo.write(angle);
            Serial.print("SERVO: ");
            Serial.println(angle);
        }
    }
}
