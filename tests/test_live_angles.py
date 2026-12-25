import cv2

from src.utils.camera import Camera
from src.detection.mediapipe_detector import MediaPipeDetector
from src.analysis.angle_calculator import AngleCalculator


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
                frame, results
            )

            landmarks = detector.get_landmarks(results)

            if landmarks:

                angles = AngleCalculator.calculate_all_angles(
                    landmarks
                )

                y_position = 40

                for joint, angle in angles.items():

                    if angle is not None:

                        text = f"{joint}: {angle:.1f}"

                        cv2.putText(
                            frame,
                            text,
                            (20, y_position),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.55,
                            (0, 255, 0),
                            2
                        )

                    y_position += 35

            cv2.imshow(
                "AI Fitness - Live Joint Angles",
                frame
            )

            if cv2.waitKey(1) & 0xFF == 27:
                break

    finally:

        camera.release()
        detector.close()


if __name__ == "__main__":
    main()