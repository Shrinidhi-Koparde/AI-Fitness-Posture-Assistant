import cv2

from src.utils.camera import Camera
from src.detection.mediapipe_detector import MediaPipeDetector


def main():

    camera = Camera(camera_index=1)

    detector = MediaPipeDetector()

    try:

        camera.start()

        while True:

            frame = camera.read_frame()

            if frame is None:
                break

            results = detector.detect(frame)

            frame = detector.draw_landmarks(
                frame,
                results
            )

            landmarks = detector.get_landmarks(results)

            if landmarks:

                cv2.putText(
                    frame,
                    "BODY DETECTED",
                    (20, 150),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Landmarks: {len(landmarks)}",
                    (20, 185),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

            else:

                cv2.putText(
                    frame,
                    "NO BODY DETECTED",
                    (20, 150),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

            cv2.imshow(
                "AI Fitness - MediaPipe Pose Detection",
                frame
            )

            if cv2.waitKey(1) & 0xFF == 27:
                break

    finally:

        camera.release()
        detector.close()


if __name__ == "__main__":
    main()