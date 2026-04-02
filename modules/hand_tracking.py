import cv2
import mediapipe as mp
import math

def find_camera():
    """Check which camera indexes are available"""
    print("Checking available camera indexes...")
    for i in range(5):  # check first 5 indexes
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            print(f"Camera index {i} is available")
            cap.release()
        else:
            print(f"Camera index {i} is NOT available")

def run():
    find_camera()  # Check available cameras first

    # Try opening the default camera
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("Failed to open camera 0. Try another index from above.")
        return

    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands()
    mp_draw = mp.solutions.drawing_utils

    while True:
        success, img = cap.read()
        if not success:
            print("Failed to grab frame")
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

                # Draw base hand skeleton
                mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

                # 🔥 AR Circle around palm
                cx, cy = lm_list[9]
                cv2.circle(img, (cx, cy), 80, (255, 255, 0), 2)
                cv2.circle(img, (cx, cy), 120, (0, 255, 255), 2)

                # 🔥 Glowing dots on landmarks
                for point in lm_list:
                    cv2.circle(img, point, 6, (255, 255, 0), -1)
                    cv2.circle(img, point, 3, (0, 255, 255), -1)

                # 🔥 Connect ALL fingers (AR network)
                tips = [4, 8, 12, 16, 20]
                for i in range(len(tips) - 1):
                    x1, y1 = lm_list[tips[i]]
                    x2, y2 = lm_list[tips[i + 1]]

                    cv2.line(img, (x1, y1), (x2, y2), (255, 255, 0), 6)
                    cv2.line(img, (x1, y1), (x2, y2), (255, 0, 0), 2)

                # 🔥 Distance between thumb & index
                x1, y1 = lm_list[4]
                x2, y2 = lm_list[8]
                length = math.hypot(x2 - x1, y2 - y1)
                cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
                cv2.putText(img, f'Dist: {int(length)}', (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("Hand AR UI", img)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run()