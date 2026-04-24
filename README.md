# 🏠 Smart Home System (Arduino + Python)

Final exam project based on Arduino and Python – implementation of a Smart Home control system.

---

## 📌 Project Description

This project represents a Smart Home control system that integrates multiple automated subsystems using an Arduino board and a Python application.

The system enables:
- home automation control
- serial communication with Arduino
- email notifications
- data logging to ThingSpeak platform
- remote mode control (serial + email)

---

## ⚙️ System Components

### 🌡️ 1. Ventilation System
- DC motor / fan controlled via relay
- LM35 temperature sensor
- Automatic mode:
  - > 30°C → ventilation ON
  - < 24°C → ventilation OFF

---

### 💡 2. Lighting System
- White LED + relay
- Photoresistor (LDR)
- Automatic mode:
  - < 30% light → LED ON
- Supports manual control (button / serial / email)
- Auto mode disables when manual mode is active

---

### 🚶 3. Motion Detection System
- PIR sensor
- LED indicator
- Behavior:
  - Motion detected → LED ON for 10 seconds
  - If motion continues → LED stays ON
  - Email notification is sent on detection
- Disables lighting system while active

---

### 🚗 4. Garage Door System
- Ultrasonic distance sensor
- Servo motor
- Logic:
  - < 10 cm → door opens (90°)
  - > 10 cm → door closes (0°)

---

### 🚨 5. Emergency System
- Emergency button
- Red and green LEDs
- When activated:
  - all systems are disabled except motion detection
  - red LED turns ON
  - email notification is sent
- Can only be deactivated via email command
- Green LED indicates inactive state

---

## 🧠 Python Application

The Python script handles:

- serial communication with Arduino
- sending data to ThingSpeak
- collecting sensor readings
- storing daily statistics
- sending daily email reports

---

## 📊 ThingSpeak Integration

Each sensor is mapped to a separate field:

- temperature
- light level
- motion count
- door openings count

Data is continuously uploaded when readings are received.

---

## 📧 Email Functionality

The system sends email notifications for:
- motion detection events
- mode changes
- emergency activation/deactivation
- daily summary reports

---

## 🔌 System Control

All modes can be controlled via:
- 📟 Serial Monitor (Arduino Serial Communication)
- 📧 Email subject commands
- 🧠 Python application

---

## 📁 Project Structure
