import cv2
import mediapipe as mp
import numpy as np
import math

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# Arm base position (fixed, like a shoulder mounted on a table)
BASE_X, BASE_Y = 320, 460
UPPER_ARM_LEN = 150
FOREARM_LEN = 130

def inverse_kinematics(target_x, target_y):
    dx = target_x - BASE_X
    dy = target_y - BASE_Y
    dist = math.hypot(dx, dy)
    dist = min(dist, UPPER_ARM_LEN + FOREARM_LEN - 1)
    dist = max(dist, abs(UPPER_ARM_LEN - FOREARM_LEN) + 1)

    a = UPPER_ARM_LEN
    b = FOREARM_LEN
    c = dist

    angle_a = math.acos((a**2 + c**2 - b**2) / (2 * a * c))
    base_angle = math.atan2(dy, dx)
    shoulder_angle = base_angle - angle_a

    elbow_x = BASE_X + a * math.cos(shoulder_angle)
    elbow_y = BASE_Y + a * math.sin(shoulder_angle)

    return (int(elbow_x), int(elbow_y))

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    target_x, target_y = BASE_X, BASE_Y - 100
    gripping = False

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            index_tip = hand_landmarks.landmark[8]
            thumb_tip = hand_landmarks.landmark[4]

            target_x = int(index_tip.x * w)
            target_y = int(index_tip.y * h)

            thumb_x = int(thumb_tip.x * w)
            thumb_y = int(thumb_tip.y * h)

            pinch_dist = math.hypot(target_x - thumb_x, target_y - thumb_y)
            gripping = pinch_dist < 40

            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    elbow = inverse_kinematics(target_x, target_y)

    # Draw the robot arm
    cv2.circle(frame, (BASE_X, BASE_Y), 12, (100, 100, 100), -1)
    cv2.line(frame, (BASE_X, BASE_Y), elbow, (0, 140, 255), 8)
    cv2.circle(frame, elbow, 8, (0, 200, 200), -1)
    cv2.line(frame, elbow, (target_x, target_y), (0, 140, 255), 8)

    gripper_color = (0, 0, 255) if gripping else (0, 255, 0)
    cv2.circle(frame, (target_x, target_y), 12, gripper_color, -1)

    status = "GRIPPING" if gripping else "OPEN"
    cv2.putText(frame, f"Gripper: {status}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, gripper_color, 2)
    cv2.putText(frame, "Move index finger to control arm | Pinch thumb+index to grip", (10, h - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    cv2.imshow("Hand-Controlled Robot Arm Simulator", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()