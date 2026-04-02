import cv2
import mediapipe as mp
import time

def run():
    cap = cv2.VideoCapture(0)

    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(max_num_hands=1)
    mp_draw = mp.solutions.drawing_utils

    prev_x = 0
    gesture = ""

    instruments = ["Swipe1", "Swipe2", "Swipe3", "Swipe4", "Swipe5"]
    current_index = 0

    while True:
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)
        h, w, _ = img.shape

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        if results.multi_hand_landmarks:
            for handLms in results.multi_hand_landmarks:
                lm_list = []

                for id, lm in enumerate(handLms.landmark):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append((cx, cy))

                # Draw hand
                mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

                # Use index finger tip (id 8)
                x, y = lm_list[8]

                # Detect swipe
                if prev_x != 0:
                    diff = x - prev_x

                    if diff > 40:
                        gesture = "RIGHT"
                        current_index = (current_index + 1) % len(instruments)
                        time.sleep(0.3)

                    elif diff < -40:
                        gesture = "LEFT"
                        current_index = (current_index - 1) % len(instruments)
                        time.sleep(0.3)

                prev_x = x

        # 🔥 TOP TEXT
        cv2.putText(img,
                    f"NEXT -> {instruments[current_index]}",
                    (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255, 255, 0), 3)

        # 🔥 DRAW UI BOXES
        box_width = 120
        box_height = 60

        for i, name in enumerate(instruments):
            x1 = 50 + i * (box_width + 10)
            y1 = h - 100

            color = (0, 255, 0) if i == current_index else (50, 50, 50)

            cv2.rectangle(img, (x1, y1),
                          (x1 + box_width, y1 + box_height),
                          color, -1)

            cv2.putText(img, name,
                        (x1 + 10, y1 + 35),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6, (0, 0, 0), 2)

        cv2.imshow("Air Swipe Controller", img)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()