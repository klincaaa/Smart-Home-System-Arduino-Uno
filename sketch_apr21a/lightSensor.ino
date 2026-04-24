extern bool emergency;

int lightSensor = 0;

void setupLig() {
  pinMode(A1, INPUT);
  pinMode(9, OUTPUT);
}

void loopLig() {
  if (emergency) {
    digitalWrite(9, LOW);
    return;
  }

  lightValue = analogRead(A1);   // ✔ KLJUČNO

  if (lightValue > 600) {
    digitalWrite(9, HIGH);
  } else {
    digitalWrite(9, LOW);
  }
}