import cv2

from src.utils.camera import Camera
from src.detection.mediapipe_detector import MediaPipeDetector
from src.analysis.angle_calculator import AngleCalculator
from src.exercises.squat import SquatDetector


def main():

    camera = Camera(camera_index=1)

    detector = MediaPipeDetector()

    squat = SquatDetector()

    try:

        camera.start()

        while True:

            frame = camera.read_frame()

            if frame is None:
                break

            # Detect body landmarks
            results = detector.detect(frame)

            frame = detector.draw_landmarks(
                frame, results
            )

            landmarks = detector.get_landmarks(results)

            if landmarks:

                # Calculate joint angles
                angles = AngleCalculator.calculate_all_angles(
                    landmarks
                )

                # Analyse squat movement
                result = squat.analyze(angles)

                # Display information
                information = [
                    "EXERCISE: SQUAT",
                    f"REPETITIONS: {result['counter']}",
                    f"STAGE: {result['stage']}",
                    f"FEEDBACK: {result['feedback']}"
                ]

                if result.get("knee_angle") is not None:
                    information.append(
                        f"KNEE ANGLE: {result['knee_angle']:.1f}"
                    )

                y = 40

                for text in information:

                    cv2.putText(
                        frame,
                        text,
                        (20, y),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7,
                        (0, 255, 0),
                        2
                    )

                    y += 40

            else:

                cv2.putText(
                    frame,
                    "BODY NOT DETECTED",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

            cv2.imshow(
                "AI Fitness - Live Squat Detection",
                frame
            )

            if cv2.waitKey(1) & 0xFF == 27:
                break

    finally:

        camera.release()
        detector.close()


if __name__ == "__main__":
    main()