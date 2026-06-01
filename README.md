# Smart DNA Pattern Analyzer for Mutation and Risk Detection

## Project Overview

This project is an educational IoT-based bioinformatics prototype. It analyzes a DNA sequence, compares it with a fixed reference DNA sequence, detects mutations, calculates GC/AT content, checks for simulated risk markers, and classifies the result as:

- Normal
- Low Risk
- Medium Risk
- High Risk

The system includes three main parts:

1. **Python Flask Server**: receives the DNA sample and performs the analysis.
2. **ESP32 Client**: sends the DNA sample to the Flask server through Wi-Fi and receives the analysis result.
3. **Arduino Output Unit**: receives the risk level from ESP32 and displays it using LEDs and a buzzer.

> This project is for educational and simulation purposes only. It is not a real medical diagnostic system.

## Project Structure

```text
Smart-DNA-Analyzer/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── server/
│   └── dna_server.py
│
├── ESP32_DNA_Client/
│   └── ESP32_DNA_Client.ino
│
└── Arduino_Risk_Display/
    └── Arduino_Risk_Display.ino
```

## Hardware Components

- ESP32 development board
- Arduino UNO
- Green LED
- Yellow LED
- Red LED
- Buzzer
- Resistors
- Jumper wires
- Breadboard

## Software Requirements

- Python 3
- Flask
- Arduino IDE
- ESP32 board package for Arduino IDE

Install the Python requirement:

```bash
pip install -r requirements.txt
```

## How to Run the Project

### 1. Run the Flask server

Open the `server` folder and run:

```bash
python dna_server.py
```

The server will run on:

```text
http://0.0.0.0:5000
```

From a browser on the same laptop, you can open:

```text
http://127.0.0.1:5000
```

### 2. Configure the ESP32 code

Open:

```text
ESP32_DNA_Client/ESP32_DNA_Client.ino
```

Edit these lines:

```cpp
const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";
String serverURL = "http://YOUR_PC_IP:5000/analyze";
```

Replace `YOUR_PC_IP` with the IPv4 address of the laptop running the Flask server.

### 3. Upload the ESP32 code

Upload `ESP32_DNA_Client.ino` to the ESP32 board using Arduino IDE.

### 4. Upload the Arduino code

Upload `Arduino_Risk_Display.ino` to the Arduino UNO using Arduino IDE.

### 5. Test the system

Open the ESP32 Serial Monitor and enter a DNA sequence, for example:

```text
ATGACGTTAACCGGTT
```

The ESP32 sends the sequence to the server, receives the result, prints the analysis on the Serial Monitor, and sends the risk level to the Arduino.

## Risk Output Logic

| Risk Level | Output |
|---|---|
| Normal | Green LED ON |
| Low Risk | Green LED ON + short buzzer beep |
| Medium Risk | Yellow LED ON + repeated buzzer beeps |
| High Risk | Red LED ON + long buzzer beep |

## Notes

- Do not upload real Wi-Fi passwords or private API keys to GitHub.
- The uploaded GitHub version uses placeholder Wi-Fi credentials.
- The DNA markers and risk levels are simulated for learning purposes.
