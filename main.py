import cv2 as cv
import numpy as np
import mediapipe as mp
import pyautogui as pa
import math

prev_smooth_x = None
prev_smooth_y = None
alpha_pos = 0.7
lc_old_state = False
lc_current_state = False
rc_old_state = False
rc_current_state = False
screen_width, screen_height = pa.size()
pa.FAILSAFE = False
cursor_old_x = None
cursor_old_y = None
current_scroll_y = 0
previous_scroll_y = 0

cap = cv.VideoCapture(0)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

with mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7) as hands:

    while True:
        success, frame = cap.read()
        if not success:
            break
        frame = cv.flip(frame, 1)
        frame_height, frame_width, _ = frame.shape
        frame = cv.resize(frame, (frame_width, frame_height))
        frame_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                landmarks = [(int(lm.x * frame_width), int(lm.y * frame_height))
                             for lm in hand_landmarks.landmark]
                raw_x, raw_y = landmarks[8]

                raw_x = np.interp(raw_x, (150, frame_width - 150), (0, screen_width))
                raw_y = np.interp(raw_y, (110, frame_height - 110), (0, screen_height))

                if prev_smooth_x is None:
                    cursor_new_x, cursor_new_y = raw_x, raw_y
                else:
                    cursor_new_x = int(alpha_pos * raw_x + (1 - alpha_pos) * prev_smooth_x)
                    cursor_new_y = int(alpha_pos * raw_y + (1 - alpha_pos) * prev_smooth_y)
                prev_smooth_x, prev_smooth_y = cursor_new_x, cursor_new_y

                if cursor_old_x is None:
                    cursor_old_x = cursor_new_x
                    cursor_old_y = cursor_new_y
                    continue
                else:
                    dx = abs(cursor_old_x - cursor_new_x)
                    dy = abs(cursor_old_y - cursor_new_y)

                index_up  = landmarks[8][1] < landmarks[6][1]
                index_down = landmarks[8][1] > landmarks[6][1]
                middle_up  = landmarks[12][1] < landmarks[10][1]
                middle_down = landmarks[12][1] > landmarks[10][1]

# LEFT-CLICK
                if index_down and middle_up:
                    if not lc_current_state:
                        pa.click()
                    lc_current_state = True
                    rc_current_state = False

# RIGHT-CLICK
                elif index_up and middle_down:
                    if not rc_current_state:
                        pa.rightClick(cursor_new_x, cursor_new_y)
                    rc_current_state = True
                    lc_current_state = False

# MOVE
                elif index_up and middle_up and not rc_current_state and not lc_current_state:
                    if dx > 8 or dy > 8:
                        pa.moveTo(cursor_new_x, cursor_new_y)
                    cursor_old_x = cursor_new_x
                    cursor_old_y = cursor_new_y

                else:
                    lc_current_state = False
                    rc_current_state = False

        else:
            prev_smooth_x = None
            prev_smooth_y = None
            cursor_old_x = None
            cursor_old_y = None
            lc_current_state = False
            lc_old_state = False
            rc_current_state = False
            rc_old_state = False

        cv.imshow("GestureMouse", frame)
        if cv.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv.destroyAllWindows()