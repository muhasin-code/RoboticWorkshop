# 🚨 Real-Time Intrusion Detection Radar System

This project implements a simple, real-time radar system using an **Arduino Uno**, an **Ultrasonic Sensor (HC-SR04)**, and a **Servo Motor (SG90)**.
The system sweeps a 150-degree area, measures object distance, triggers audible/visual alarms when too close, and displays a radar interface on a PC using **Python + PyGame**.

---

## ✨ Features

* **150° Sweep**: Servo-controlled sensor scans a wide arc.
* **Real-Time Data**: Continuously measures distance in centimeters.
* **Integrated Alarm**: LED + Buzzer trigger high-frequency alarm for objects closer than **15 cm**.
* **Visual Interface**: Python application displays a graphical radar in real-time.
* **Responsive Alarm**: Alarm frequency increases as object distance decreases.

---

## 🛠️ Hardware Requirements

| Component                 | Quantity | Notes                        |
| ------------------------- | -------- | ---------------------------- |
| Arduino Uno               | 1        | Main microcontroller         |
| HC-SR04 Ultrasonic Sensor | 1        | For distance measurement     |
| SG90 Micro Servo Motor    | 1        | Used for sweeping the sensor |
| Piezo Buzzer              | 1        | Audible alarm                |
| LED + 220Ω Resistor       | 1        | Visual alarm (Pin 13)        |
| Breadboard                | 1        | For circuit mounting         |
| Jumper Wires              | Varies   | For connections              |

---

## 🔌 Wiring and Connections

Ensure all connections are stable to avoid noisy readings.

| Arduino Pin | Component Pin           | Purpose          |
| ----------- | ----------------------- | ---------------- |
| Digital 9   | HC-SR04 TRIG            | Trigger (Output) |
| Digital 10  | HC-SR04 ECHO            | Echo (Input)     |
| Digital 6   | Servo Signal            | Servo Control    |
| Digital 11  | Buzzer Signal           | Audible Alarm    |
| Digital 13  | LED Anode (+)           | Visual Alarm     |
| 5V          | HC-SR04 VCC / Servo VCC | Power Supply     |
| GND         | All GND connections     | Ground           |

---

## 💻 Software Setup

### 1. Arduino Firmware (C++)

The Arduino sketch handles:

* Servo movement
* Distance measurement
* Alarm triggering logic

**Library Required:**
`Servo.h` (included with the Arduino IDE)

**Installation Steps:**

1. Open **Arduino IDE**
2. Load `arduino_radar_firmware.ino`
3. Select **Board:** Arduino Uno
4. Select correct **Port (COMX)**
5. Click **Upload**

---

### 2. PC Interface (Python)

The radar visualization requires:

* Python 3
* `pyserial`
* `pygame`

**Install Dependencies:**

```bash
pip install pyserial pygame
```

**Configuration:**

* Open `radar_python.py`
* Update the serial port:

```python
SERIAL_PORT = 'COMX'   # Replace COMX with Arduino port (e.g., 'COM5')
```

* Save the file.

---

## 🚀 Usage

### ✅ Step 1: Upload the Arduino Firmware

Once uploaded, the servo begins sweeping automatically.

### ✅ Step 2: Release the Serial Port

Make sure **Serial Monitor in Arduino IDE is CLOSED** before running the Python script.

### ✅ Step 3: Run the Radar Visualizer

In terminal:

```bash
python radar_python.py
```

A real-time radar display window will open.

---

## ⚙️ Customization (Arduino Code)

To change alarm sensitivity, modify the threshold in `scanAndCheck()`:

```cpp
// --- ALARM LOGIC ---
if (distance > 0 && distance < 15) {  // <--- CHANGE THIS VALUE
    // alarm code
} else {
    // no alarm
}
```

Change **15** to a higher value (e.g., **30**) for earlier warnings.

---

## 📝 License

This project is open-source and licensed under the **MIT License**.