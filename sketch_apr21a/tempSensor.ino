#include "DHT.h"

#define DHTPIN 12
#define DHTTYPE DHT11
#define RELAY_PIN 13

DHT dht(DHTPIN, DHTTYPE);

bool heaterState = false;

void setupTemp() {
  dht.begin();
  pinMode(RELAY_PIN, OUTPUT);
}

void loopTemp() {
  if (emergency) {
    digitalWrite(RELAY_PIN, HIGH);
    return;
  }

  currentTemp = dht.readTemperature();  // ✔ KLJUČNO

  if (isnan(currentTemp)) return; // zaštita

  if (currentTemp >= 30) heaterState = true;
  if (currentTemp <= 24) heaterState = false;

  digitalWrite(RELAY_PIN, heaterState ? LOW : HIGH);
}