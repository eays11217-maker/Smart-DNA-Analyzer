#include <WiFi.h>
#include <HTTPClient.h>

// IMPORTANT: Replace WiFi name, WiFi password, and server IP before uploading to ESP32.

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";

String serverURL = "http://YOUR_PC_IP:5000/analyze";

// Serial2 for Arduino communication
#define ESP32_TX 17
#define ESP32_RX 16

String extractStringValue(String json, String key) {
  String searchKey = "\"" + key + "\":";
  int keyIndex = json.indexOf(searchKey);

  if (keyIndex == -1) {
    return "Not Found";
  }

  int firstQuote = json.indexOf("\"", keyIndex + searchKey.length());
  int secondQuote = json.indexOf("\"", firstQuote + 1);

  if (firstQuote == -1 || secondQuote == -1) {
    return "Not Found";
  }

  return json.substring(firstQuote + 1, secondQuote);
}

String extractNumberValue(String json, String key) {
  String searchKey = "\"" + key + "\":";
  int keyIndex = json.indexOf(searchKey);

  if (keyIndex == -1) {
    return "Not Found";
  }

  int colonIndex = json.indexOf(":", keyIndex);
  int commaIndex = json.indexOf(",", colonIndex);

  if (commaIndex == -1) {
    commaIndex = json.indexOf("}", colonIndex);
  }

  if (colonIndex == -1 || commaIndex == -1) {
    return "Not Found";
  }

  String value = json.substring(colonIndex + 1, commaIndex);
  value.trim();

  return value;
}

void setup() {
  Serial.begin(115200);
  Serial2.begin(9600, SERIAL_8N1, ESP32_RX, ESP32_TX);

  WiFi.begin(ssid, password);

  Serial.println("Connecting to WiFi...");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println();
  Serial.println("WiFi Connected!");
  Serial.print("ESP32 IP Address: ");
  Serial.println(WiFi.localIP());

  Serial.println();
  Serial.println("Enter DNA Sample Sequence:");
  Serial.println("Example: ATGACGTTAACCGGTT");
}

void loop() {
  if (Serial.available()) {
    String sampleDNA = Serial.readStringUntil('\n');
    sampleDNA.trim();

    if (sampleDNA.length() == 0) {
      return;
    }

    Serial.println();
    Serial.print("Sending DNA Sample: ");
    Serial.println(sampleDNA);

    if (WiFi.status() == WL_CONNECTED) {
      HTTPClient http;

      http.begin(serverURL);
      http.addHeader("Content-Type", "application/json");

      String jsonData = "{\"sample\":\"" + sampleDNA + "\"}";

      int httpResponseCode = http.POST(jsonData);

      if (httpResponseCode > 0) {
        String response = http.getString();

        String riskLevel = extractStringValue(response, "risk_level");
        String mutationCount = extractNumberValue(response, "mutation_count");
        String gcContent = extractNumberValue(response, "gc_content");
        String atContent = extractNumberValue(response, "at_content");
        String similarityScore = extractNumberValue(response, "similarity_score");

        Serial.println();
        Serial.println("========== DNA ANALYSIS RESULT ==========");
        Serial.print("Risk Level: ");
        Serial.println(riskLevel);
        Serial.print("Mutation Count: ");
        Serial.println(mutationCount);
        Serial.print("GC Content: ");
        Serial.print(gcContent);
        Serial.println("%");
        Serial.print("AT Content: ");
        Serial.print(atContent);
        Serial.println("%");
        Serial.print("Similarity Score: ");
        Serial.print(similarityScore);
        Serial.println("%");
        Serial.println("=========================================");

        // Send only risk level to Arduino
        Serial2.println(riskLevel);

        Serial.print("Sent to Arduino: ");
        Serial.println(riskLevel);
      } 
      else {
        Serial.print("Error sending request. Code: ");
        Serial.println(httpResponseCode);
      }

      http.end();
    } 
    else {
      Serial.println("WiFi disconnected!");
    }

    Serial.println();
    Serial.println("Enter another DNA Sample:");
  }
}