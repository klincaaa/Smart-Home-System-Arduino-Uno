#include <Servo.h>
extern bool emergency;
extern bool garageAuto;
extern int distanceValue;

Servo servo_4;

long readUltrasonicDistance(int triggerPin, int echoPin) {
  pinMode(triggerPin, OUTPUT);
  digitalWrite(triggerPin, LOW);
  delayMicroseconds(2);

  digitalWrite(triggerPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(triggerPin, LOW);

  pinMode(echoPin, INPUT);
  return pulseIn(echoPin, HIGH);
}

void setupGarage() {
  servo_4.attach(4);
}

void loopGarage() {
  if (emergency) {
    servo_4.write(0);
    distanceValue = 0;
    return;
  }

  if (!garageAuto) return;

  distanceValue = 0.01723 * readUltrasonicDistance(2, 3);  // ✔ KLJUČNO

  if (distanceValue > 10) {
    servo_4.write(0);
  } else {
    servo_4.write(90);
  }
}