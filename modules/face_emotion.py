import cv2
from fer.fer import FER
import numpy as np

def run():
    cap = cv2.VideoCapture(0)
    detector = FER(mtcnn=True)

    print("✅ Camera started")

    frame_count = 0
    emotions_buffer = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        display_frame = frame.copy()

        frame_count += 1

        # 🔥 Run detection only every 10 frames (stabilize)
        if frame_count % 10 == 0:
            results = detector.detect_emotions(frame)

            if results:
                emotions = results[0]["emotions"]
                emotions_buffer.append(emotions)

                # keep last 5 results only
                if len(emotions_buffer) > 5:
                    emotions_buffer.pop(0)

        # 🔥 Average emotions (smooth output)
        if emotions_buffer:
            avg_emotions = {}
            for key in emotions_buffer[0].keys():
                avg_emotions[key] = np.mean([e[key] for e in emotions_buffer])

            # get dominant emotion
            emotion, score = max(avg_emotions.items(), key=lambda x: x[1])

            # 🔥 Draw dominant emotion
            cv2.putText(display_frame,
                        f"{emotion.upper()} {int(score*100)}%",
                        (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0,255,0), 2)

            # 🔥 Show ALL emotions
            y_offset = 100
            for emo, val in avg_emotions.items():
                cv2.putText(display_frame,
                            f"{emo}: {int(val*100)}%",
                            (50, y_offset),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6, (255,255,255), 2)
                y_offset += 25

        cv2.imshow("Stable Emotion Detection", display_frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run()