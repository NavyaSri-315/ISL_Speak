import cv2
import mediapipe as mp
import joblib

# Load trained model
model = joblib.load("sign_model.pkl")

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Webcam
cap = cv2.VideoCapture(0)

# HD Resolution
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Large Window
cv2.namedWindow("ISL Translator", cv2.WINDOW_NORMAL)
cv2.resizeWindow("ISL Translator", 1600, 1000)

predicted_sign = ""

while True:

    success, frame = cap.read()

    if not success:
        break

    # Mirror effect
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    # Reset prediction when no hand is visible
    if not results.multi_hand_landmarks:
        predicted_sign = ""

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            landmarks = []

            for lm in hand_landmarks.landmark:
                landmarks.extend([lm.x, lm.y, lm.z])

            prediction = model.predict([landmarks])

            predicted_sign = prediction[0]

            # Draw hand landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    # Show textbox only when prediction exists
    if predicted_sign:

        font = cv2.FONT_HERSHEY_DUPLEX
        font_scale = 2.0
        thickness = 4
        padding = 20

        (text_width, text_height), _ = cv2.getTextSize(
            predicted_sign,
            font,
            font_scale,
            thickness
        )

        box_width = text_width + (padding * 2)
        box_height = text_height + (padding * 2)

        # Premium dark background
        cv2.rectangle(
            frame,
            (20, 20),
            (20 + box_width, 20 + box_height),
            (15, 15, 15),
            -1
        )

        # Gold text
        cv2.putText(
            frame,
            predicted_sign,
            (20 + padding, 20 + text_height + 5),
            font,
            font_scale,
            (0, 215, 255),
            thickness
        )

    cv2.imshow("ISL Translator", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()