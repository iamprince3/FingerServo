import cv2
import time
import serial
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision


# ==============================
# CONFIGURATION
# ==============================

SERIAL_PORT = "COM6"
BAUD_RATE = 115200

CAMERA_INDEX = 0
MODEL_PATH = "python/hand_landmarker.task"

# 0–10 fingers → 0–180°
FINGER_ANGLES = {
    0: 0,
    1: 18,
    2: 36,
    3: 54,
    4: 72,
    5: 90,
    6: 108,
    7: 126,
    8: 144,
    9: 162,
    10: 180,
}


# ==============================
# CONNECT ESP
# ==============================

try:
    esp = serial.Serial(
        SERIAL_PORT,
        BAUD_RATE,
        timeout=1
    )

    time.sleep(2)

    print("================================")
    print(" ServoSense")
    print("================================")
    print(f"ESP connected: {SERIAL_PORT}")
    print("Two-hand finger control active")
    print("================================")

except Exception as e:
    print("ESP ERROR:", e)
    esp = None


# ==============================
# MEDIAPIPE
# ==============================

base_options = python.BaseOptions(
    model_asset_path=MODEL_PATH
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5,
)

detector = vision.HandLandmarker.create_from_options(options)


# ==============================
# FINGER COUNT
# ==============================

def count_fingers(hand):
    """
    Count fingers using landmark geometry.
    """

    fingers = 0

    # Landmark indexes
    # Thumb: 4
    # Index: 8
    # Middle: 12
    # Ring: 16
    # Pinky: 20

    # Thumb
    if hand[4].x > hand[3].x:
        fingers += 1

    # Index
    if hand[8].y < hand[6].y:
        fingers += 1

    # Middle
    if hand[12].y < hand[10].y:
        fingers += 1

    # Ring
    if hand[16].y < hand[14].y:
        fingers += 1

    # Pinky
    if hand[20].y < hand[18].y:
        fingers += 1

    return fingers


# ==============================
# CAMERA
# ==============================

cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print("ERROR: Camera could not be opened.")
    raise SystemExit


# ==============================
# CONTROL VARIABLES
# ==============================

last_fingers = -1
last_angle = -1
last_send_time = 0

SEND_DELAY = 0.20

start_time = time.time()


# ==============================
# MAIN LOOP
# ==============================

while True:

    ret, frame = cap.read()

    if not ret:
        print("Camera frame error.")
        break

    # Mirror camera
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb
    )

    timestamp = int(
        (time.time() - start_time) * 1000
    )

    result = detector.detect_for_video(
        mp_image,
        timestamp
    )

    total_fingers = 0

    # ==========================
    # PROCESS BOTH HANDS
    # ==========================

    if result.hand_landmarks:

        for hand in result.hand_landmarks:

            fingers = count_fingers(hand)

            total_fingers += fingers

            # Draw landmarks
            for landmark in hand:

                x = int(
                    landmark.x * frame.shape[1]
                )

                y = int(
                    landmark.y * frame.shape[0]
                )

                cv2.circle(
                    frame,
                    (x, y),
                    4,
                    (0, 255, 0),
                    -1
                )

    # Safety clamp
    total_fingers = max(
        0,
        min(10, total_fingers)
    )

    angle = FINGER_ANGLES[total_fingers]


    # ==========================
    # SEND TO ESP
    # ==========================

    current_time = time.time()

    if (
        esp
        and total_fingers != last_fingers
        and current_time - last_send_time >= SEND_DELAY
    ):

        try:

            command = f"{angle}\n"

            esp.write(
                command.encode("ascii")
            )

            esp.flush()

            print(
                f"Fingers: {total_fingers:2d} "
                f"→ Servo: {angle:3d}°"
            )

            last_fingers = total_fingers
            last_angle = angle
            last_send_time = current_time

        except Exception as e:

            print(
                "SERIAL ERROR:",
                e
            )


    # ==========================
    # UI
    # ==========================

    cv2.rectangle(
        frame,
        (15, 15),
        (390, 145),
        (20, 20, 20),
        -1
    )

    cv2.putText(
        frame,
        f"FINGERS : {total_fingers}/10",
        (30, 55),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"SERVO   : {angle} deg",
        (30, 95),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (0, 200, 255),
        2
    )

    status = (
        "ESP CONNECTED"
        if esp
        else "ESP DISCONNECTED"
    )

    cv2.putText(
        frame,
        status,
        (30, 130),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (0, 255, 0) if esp else (0, 0, 255),
        2
    )


    # ==========================
    # SHOW
    # ==========================

    cv2.imshow(
        "ServoSense - Two Hand Control",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q") or key == 27:
        break


# ==============================
# CLEANUP
# ==============================

cap.release()

cv2.destroyAllWindows()

detector.close()

if esp:
    esp.close()

print("ServoSense stopped.")