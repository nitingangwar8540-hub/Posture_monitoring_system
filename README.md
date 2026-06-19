# Smart Vision-Based Posture and Attention Monitoring System

## Overview

This project is an AI-powered posture and attention monitoring system that uses a laptop webcam to detect user posture, track attention levels, generate alerts, and maintain session statistics in real time.

### Technologies Used

- Python 3.11
- OpenCV
- MediaPipe
- NumPy
- ESP32 (Future Hardware Integration)

---

## Features

- Real-time posture detection
- Attention monitoring
- Threshold-based alerts
- Focus and posture scoring
- Session logging
- Future ESP32 buzzer integration

---

## Project Structure

POSTURE_MONITOR_PROJECT/

├── src/

├── hardware/

├── assets/

├── data/

├── logs/

├── requirements.txt

├── README.md

└── .gitignore

---

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/nitingangwar8540-hub/Posture_monitoring_system.git
```

### Step 2: Open Project Folder

```bash
cd Posture_monitoring_system
```

### Step 3: Create Virtual Environment

```bash
py -3.11 -m venv venv
```

### Step 4: Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Project

```bash
python src/main.py
```

---

## Requirements

- Python 3.11
- Webcam
- Windows 10/11

---

## Expected Output

The system will:

- Open the webcam
- Detect body landmarks
- Monitor posture
- Track attention level
- Generate alerts when thresholds are exceeded
- Display posture and focus statistics

---

## Future Enhancements

- ESP32 Buzzer Alerts
- Mobile Application
- Cloud Analytics
- Advanced AI-Based Posture Classification

---

## Author

Nitin Gangwar
