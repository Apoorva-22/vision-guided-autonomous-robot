# Vision-Guided Autonomous Mobile Robot

A Raspberry Pi–based mobile robot prototype capable of real-time face detection, recognition, and directional navigation using OpenCV, Python, and Arduino-based motor control.

---

## Project Overview

This project demonstrates a vision-guided robotic system designed for real-time human detection and navigation. The system processes live camera input using computer vision techniques and generates navigation commands for robotic movement.

The project was recreated in a simplified and modular form for portfolio and educational purposes based on concepts explored during an internship/research environment.

---

## Features

- Real-time camera streaming
- Face detection using OpenCV
- Vision-guided navigation logic
- Arduino-based motor communication
- Directional navigation command generation
- Modular software architecture

---

## System Architecture

![Architecture](assets/architecture/architecture.png)

## Navigation Workflow

![Workflow](assets/architecture/workflow.png)

---

## Technology Stack

### Software
- Python
- OpenCV
- face_recognition
- PySerial

### Hardware
- Raspberry Pi
- Arduino
- USB Camera
- Motor Driver
- Mecanum Wheel Platform

---

## Workflow Pipeline

```text
Camera Feed
   ↓
Face Detection
   ↓
Face Recognition
   ↓
Position Processing
   ↓
Navigation Decision
   ↓
Arduino Serial Communication
   ↓
Motor Control
```

---

## Current Demo Output

### Face Detection Pipeline

![Detection Demo](assets/screenshots/face_detection_demo.png)

### System Initialization

![Terminal Output](assets/screenshots/terminal_output.png)

---

## Navigation Decision System

The navigation controller estimates face position relative to the frame center and generates directional movement commands.

Example outputs:

```bash
[NAVIGATION] MOVE LEFT
[NAVIGATION] MOVE RIGHT
[NAVIGATION] MOVE FORWARD
[NAVIGATION] STOP
[NAVIGATION] SEARCHING
```
---
## ARDUINO (sample communication receiver)
The Arduino sketch included in this repository is a simplified demonstration module for serial command reception and does not represent the original deployment firmware.

---
## Note

This repository focuses primarily on the software architecture, computer vision pipeline, and navigation logic recreated for portfolio purposes.

Hardware deployment assets, proprietary implementation details, and organization-specific configurations are intentionally excluded.