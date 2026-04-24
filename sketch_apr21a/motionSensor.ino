const int pirPin = 7;
const int ledPin = 8;

unsigned long lastMotionTime = 0;
const unsigned long delayTime = 10000;

bool lastPirState = LOW;

void setupPir() {
  pinMode(pirPin, INPUT);
  pinMode(ledPin, OUTPUT);
}


void loopPir() {
  if (emergency) {
    digitalWrite(ledPin, HIGH);
    pirState = 0;   // ✔ bitno
    return;
  }

  pirState = digitalRead(pirPin);   // ✔ KLJUČNO

  if (pirState == HIGH) {
    lastMotionTime = millis();
    digitalWrite(ledPin, HIGH);
  }

  if (millis() - lastMotionTime > delayTime) {
    digitalWrite(ledPin, LOW);
  }
}