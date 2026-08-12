# Hand-Gesture Controlled Robot Arm Simulator

A 2D robot arm simulation controlled entirely by hand gestures via webcam, using MediaPipe for real-time hand tracking and inverse kinematics to move the arm naturally.

## Features
- Real-time hand tracking using MediaPipe
- Inverse kinematics for natural shoulder-elbow arm movement
- Pinch gesture (thumb + index finger) to simulate gripping
- Visual feedback showing gripper state (open/closed)

## Tech Stack
Python, OpenCV, MediaPipe, NumPy

## How to run
1. `pip install opencv-python mediapipe numpy`
2. `python robot_arm.py`
3. Move your index finger in front of the camera to control the arm
4. Pinch your thumb and index finger together to "grip"

## Demo
*(screenshot coming soon)*
