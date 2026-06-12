# 📦 2D Box Puzzle Game

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)

An interactive 2D Box puzzle game built using **Computer Vision**. This project uses real-time webcam feed and hand-tracking to let players grab, rotate, and pack virtual geometric blocks into a designated container using natural hand gestures. 

## ✨ Features
* **Real-Time Hand Tracking:** Utilizes Google's MediaPipe to accurately map 21 3D hand landmarks.
* **Pinch-to-Grab Mechanic:** Intuitive gesture control. Bring your index finger and thumb together to select and drag a block.
* **Gesture Rotation:** Touch your middle finger to your thumb while holding a block to rotate it 90 degrees.
* **Auto-Snap & Collision Detection:** Backend matrix logic ensures blocks only snap into place if the orientation and coordinates are perfectly matched.

## 🛠️ Tech Stack
* **Language:** Python
* **Libraries:** `OpenCV` (Webcam & Rendering), `MediaPipe` (Hand Landmark Tracking), `NumPy` & `Math` (Spatial Logic)

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Febro24/2D-Box-Puzzle-game](https://github.com/Febro24/2D-Box-Puzzle-game)
   cd 2D-Box-Puzzle-game
