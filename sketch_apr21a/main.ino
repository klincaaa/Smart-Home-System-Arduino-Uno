void handleSerial() {
  if (Serial.available()) {
    cmd = Serial.readStringUntil('\n');
    cmd.trim();

    if (cmd == "VENT_ON") ventAuto = true;
    if (cmd == "VENT_OFF") ventAuto = false;

    if (cmd == "LIGHT_ON") lightAuto = true;
    if (cmd == "LIGHT_OFF") lightAuto = false;

    if (cmd == "MOTION_ON") motionAuto = true;
    if (cmd == "MOTION_OFF") motionAuto = false;

    if (cmd == "GARAGE_ON") garageAuto = true;
    if (cmd == "GARAGE_OFF") garageAuto = false;

    if (cmd == "EMERGENCY_ON") emergency = true;
    if (cmd == "EMERGENCY_OFF") emergency = false;
  }
}

void sendData() {
  Serial.print("T:");
  Serial.print(currentTemp);

  Serial.print(",L:");
  Serial.print(lightValue);

  Serial.print(",P:");
  Serial.print(pirState);

  Serial.print(",D:");
  Serial.println(distanceValue);
}

void loopEmergency() {
  digitalWrite(9, LOW);
  digitalWrite(8, HIGH);
  digitalWrite(13, HIGH);
}

void setup() {
  Serial.begin(9600);

  setupGarage();
  setupPir();
  setupLig();
  setupTemp();
  setupB();

    Serial.begin(9600);

}

void loop() {
Serial.print("A0=");
  Serial.println(analogRead(A0));
  delay(500);

  handleSerial();

  // EMERGENCY PRIORITY
  if (emergency) {
    loopEmergency();
    return;
  }

  // SISTEMI
  loopGarage();

  if (motionAuto) loopPir();
  if (lightAuto) loopLig();
  if (ventAuto) loopTemp();

  loopB();

  // 🔴 KLJUČNA STVAR: SLANJE PODATAKA KA PYTHON-U
  sendData();
}