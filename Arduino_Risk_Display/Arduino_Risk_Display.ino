#include <SoftwareSerial.h>

SoftwareSerial espSerial(10, 11); 
// Arduino Pin 10 = RX from ESP32 GPIO17
// Arduino Pin 11 = TX not used

#define GREEN_LED 4
#define YELLOW_LED 5
#define RED_LED 6
#define BUZZER 7

String riskLevel = "";

void setup() {
  Serial.begin(9600);
  espSerial.begin(9600);

  pinMode(GREEN_LED, OUTPUT);
  pinMode(YELLOW_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  digitalWrite(GREEN_LED, LOW);
  digitalWrite(YELLOW_LED, LOW);
  digitalWrite(RED_LED, LOW);
  digitalWrite(BUZZER, LOW);

  Serial.println("Arduino Ready...");
  Serial.println("Waiting for Risk Level from ESP32...");
}

void loop() {
  if (espSerial.available()) {
    riskLevel = espSerial.readStringUntil('\n');
    riskLevel.trim();

    Serial.print("Received Risk Level: ");
    Serial.println(riskLevel);

    handleRiskLevel(riskLevel);
  }
}

void handleRiskLevel(String level) {
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(YELLOW_LED, LOW);
  digitalWrite(RED_LED, LOW);
  digitalWrite(BUZZER, LOW);

  if (level == "Normal") {
    digitalWrite(GREEN_LED, HIGH);
    noTone(BUZZER);
  }
  else if (level == "Low Risk") {
    digitalWrite(GREEN_LED, HIGH);

    tone(BUZZER, 1000);
    delay(200);
    noTone(BUZZER);
  }
  else if (level == "Medium Risk") {
    digitalWrite(YELLOW_LED, HIGH);

    for (int i = 0; i < 3; i++) {
      tone(BUZZER, 1000);
      delay(200);
      noTone(BUZZER);
      delay(200);
    }
  }
  else if (level == "High Risk") {
    digitalWrite(RED_LED, HIGH);

    tone(BUZZER, 1500);
    delay(1000);
    noTone(BUZZER);
  }
  else {
    Serial.println("Unknown Risk Level!");
  }
}