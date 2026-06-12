# 📦 2D Box Puzzle Game

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hand%20Tracking-orange)

An interactive 2D Box puzzle game built using **Computer Vision**. This project uses real-time webcam feed and hand-tracking to let players grab, rotate, and pack virtual geometric blocks into a designated container using natural hand gestures. 

## 🧠 Under the Hood: Algorithms & Logic

This project demonstrates several core Computer Science and algorithmic concepts:

* **Euclidean Distance (Gesture Recognition):** To detect a "pinch" gesture, the system calculates the distance between the thumb and index/middle finger using the standard 2D distance formula: 
  `d = √((x2 - x1)² + (y2 - y1)²)`
  If the distance is below a specific pixel threshold, a grab/rotate state is triggered.

* **AABB Collision Detection (Axis-Aligned Bounding Box):**
  To verify if the user is attempting to grab a specific block, the code uses AABB logic. It checks if the hand coordinates `(ix, iy)` fall strictly within the active boundaries of a block:
  `block_x < ix < (block_x + width)` AND `block_y < iy < (block_y + height)`

* **Spatial Transformation (Rotation Mechanic):**
  Rotating a 2D block 90 degrees is achieved computationally in the backend by swapping its dimensions and updating the target requirements:
  `width, height = height, width`

* **Proximity Snapping Mechanism:**
  When releasing a block, the system checks the absolute difference between the block's current coordinates and its required target coordinates. If `abs(current_x - target_x) < tolerance_level` and the orientation matches, the block perfectly snaps into place.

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
