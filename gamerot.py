import cv2
import mediapipe as mp
import math
import time

# Setup MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# --- GAME VARIABLES ---
container_x, container_y = 350, 150
container_w, container_h = 200, 200 

blocks = [
    {
        "id": "Square", "x": 50, "y": 100, "w": 100, "h": 100, 
        "color": (0, 0, 255), "placed": False, 
        "target_x": 350, "target_y": 150, "req_w": 100, "req_h": 100 
    },
    {
        "id": "Rectangle", "x": 50, "y": 250, "w": 200, "h": 100, # Initial width is 200 (horizontal)
        "color": (255, 0, 0), "placed": False, 
        "target_x": 450, "target_y": 150, "req_w": 100, "req_h": 200 # Target needs it to be vertical!
    }
]

selected_block = None 
last_rotation_time = 0 # To prevent hyper-spinning

cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success: break

    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Finger Coordinates
            ix, iy = int(hand_landmarks.landmark[8].x * w), int(hand_landmarks.landmark[8].y * h) # Index
            tx, ty = int(hand_landmarks.landmark[4].x * w), int(hand_landmarks.landmark[4].y * h) # Thumb
            mx, my = int(hand_landmarks.landmark[12].x * w), int(hand_landmarks.landmark[12].y * h) # Middle

            cv2.circle(frame, (ix, iy), 8, (255, 255, 0), cv2.FILLED)
            cv2.circle(frame, (mx, my), 8, (0, 255, 255), cv2.FILLED)

            # Distances
            pinch_dist = math.sqrt((ix - tx)**2 + (iy - ty)**2) # Index + Thumb
            rotate_dist = math.sqrt((mx - tx)**2 + (my - ty)**2) # Middle + Thumb

            # 1. Grab Logic
            if pinch_dist < 35:
                if selected_block is None:
                    for block in blocks:
                        if not block["placed"] and block["x"] < ix < block["x"] + block["w"] and block["y"] < iy < block["y"] + block["h"]:
                            selected_block = block
                            break
            
            # 2. Drag & Rotate & Snap Logic
            if selected_block is not None:
                # Drag
                selected_block["x"] = ix - int(selected_block["w"] / 2)
                selected_block["y"] = iy - int(selected_block["h"] / 2)

                # Rotate Logic (Middle finger touch thumb)
                current_time = time.time()
                if rotate_dist < 35 and (current_time - last_rotation_time) > 0.5: # 0.5 sec delay to avoid glitchy spinning
                    # Swap Width and Height
                    selected_block["w"], selected_block["h"] = selected_block["h"], selected_block["w"]
                    last_rotation_time = current_time
                    print("Block Rotated!")

                # Snap Logic (Release Pinch)
                if pinch_dist > 45:
                    # Check target coordinates AND required orientation (req_w, req_h)
                    if (abs(selected_block["x"] - selected_block["target_x"]) < 40 and 
                        abs(selected_block["y"] - selected_block["target_y"]) < 40 and
                        selected_block["w"] == selected_block["req_w"] and 
                        selected_block["h"] == selected_block["req_h"]):
                        
                        selected_block["x"] = selected_block["target_x"]
                        selected_block["y"] = selected_block["target_y"]
                        selected_block["placed"] = True
                        selected_block["color"] = (0, 255, 0) 
                    
                    selected_block = None 

    # --- RENDERING ---
    cv2.rectangle(frame, (container_x, container_y), (container_x + container_w, container_y + container_h), (255, 255, 255), 3)
    cv2.putText(frame, "Suitcase", (container_x, container_y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    all_placed = True
    for block in blocks:
        cv2.rectangle(frame, (block["x"], block["y"]), (block["x"] + block["w"], block["y"] + block["h"]), block["color"], cv2.FILLED)
        if not block["placed"]:
            all_placed = False

    if all_placed:
        cv2.putText(frame, "PERFECT PACKING!", (120, 100), cv2.FONT_HERSHEY_DUPLEX, 1.2, (0, 255, 0), 3)

    cv2.putText(frame, "Middle Finger + Thumb = Rotate", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    cv2.imshow("PerfectFit AR - Rotation Update", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()