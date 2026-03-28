# GestureMouse

A **gesture-controlled virtual mouse system** built using **Python, OpenCV, MediaPipe, and PyAutoGUI** that allows users to control their computer cursor using **hand movements and gestures**.

This project uses real-time **hand landmark detection** to simulate mouse operations such as **cursor movement, left-click, and right-click** without any physical mouse.

---

# Features

* Real-time **hand tracking using MediaPipe**
* **Cursor movement using index finger**
* **Left click gesture**
* **Right click gesture**
* **Smooth cursor movement using interpolation**
* **Gesture-based interaction (touchless control)**
* Works with any **standard webcam**

---

# Technologies Used

* **Python**
* **OpenCV**
* **MediaPipe**
* **PyAutoGUI**
* **NumPy**

---

# How It Works

The system detects **21 hand landmarks** using MediaPipe and interprets finger positions as mouse actions.

### Gesture Mapping

| Gesture                              | Action      |
| ------------------------------------ | ----------- |
| Index finger up + Middle finger up   | Move cursor |
| Index finger down + Middle finger up | Left click  |
| Index finger up + Middle finger down | Right click |

The **index fingertip** acts as a virtual cursor, and its position is mapped to screen coordinates.

---

# Installation

Clone the repository:

```bash
git clone https://github.com/Prasoon444/GestureMouse.git
cd GestureMouse
```

Install required libraries:

```bash
pip install opencv-python mediapipe pyautogui numpy
```

---

# Run the Application

```bash
python main.py
```

Make sure your **webcam is enabled**.

---

# Controls

| Key   | Function         |
| ----- | ---------------- |
| **Q** | Quit application |

---

# Project Structure

```
GestureMouse
│
├── main.py
├── README.md
├── requirements.txt
```

---

# Future Improvements

* Scroll gesture support
* Drag and drop functionality
* Multi-hand gesture support
* Gesture customization
* Click confirmation UI
* Improved gesture stability using thresholds

---

# Applications

* Touchless computer control
* Accessibility tools
* Human-computer interaction research
* Smart environments
* Computer vision demonstrations

---

# Author

**Prasoon Mishra**

Computer Vision & Python Enthusiast

---

# License

This project is licensed under the **MIT License**.
