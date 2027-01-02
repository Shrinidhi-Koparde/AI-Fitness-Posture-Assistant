import cv2

from src.detection.mediapipe_detector import MediaPipeDetector
from src.analysis.angle_calculator import AngleCalculator

from src.exercises.squat import SquatDetector
from src.exercises.pushup import PushUpDetector
from src.exercises.lunge import LungeDetector
from src.exercises.plank import PlankDetector
from src.exercises.situp import SitUpDetector
from src.exercises.jumping_jacks import JumpingJacksDetector

from src.utils.camera import Camera


EXERCISES = {
    "1": ("Squats", "squat", SquatDetector),
    "2": ("Push-ups", "pushup", PushUpDetector),
    "3": ("Lunges", "lunge", LungeDetector),
    "4": ("Plank", "plank", PlankDetector),
    "5": ("Sit-ups", "situp", SitUpDetector),
    "6": ("Jumping Jacks", "jumping_jacks", JumpingJacksDetector),
}


def select_exercise():
    print("\n========================================")
    print("       AI FITNESS POSTURE ASSISTANT")
    print("========================================")
    print("Select your workout:\n")

    for key, (name, _, _) in EXERCISES.items():
        print(f"{key}. {name}")

    print("\n0. Exit")

    while True:
        choice = input("\nEnter your choice: ").strip()

        if choice == "0":
            return None

        if choice in EXERCISES:
            return EXERCISES[choice]

        print("[ERROR] Invalid choice. Please select 0-6.")


def draw_text(frame, text, position, color=(255, 255, 255),
              scale=0.65, thickness=2):

    cv2.putText(
        frame,
        str(text),
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        color,
        thickness,
        cv2.LINE_AA
    )


def draw_dashboard(frame, exercise_name, result, fps):

    height, width = frame.shape[:2]

    # Dashboard background
    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (10, 10),
        (width - 10, 190),
        (20, 20, 20),
        -1
    )

    cv2.addWeighted(overlay, 0.65, frame, 0.35, 0, frame)

    draw_text(
        frame,
        "AI FITNESS POSTURE ASSISTANT",
        (25, 42),
        (0, 255, 0),
        0.8
    )

    draw_text(
        frame,
        f"Exercise: {exercise_name}",
        (25, 78),
        (255, 255, 255)
    )

    draw_text(
        frame,
        f"FPS: {fps}",
        (width - 150, 42),
        (0, 255, 255)
    )

    # Exercise-specific information
    if exercise_name == "Plank":

        draw_text(
            frame,
            f"Time: {result.get('formatted_time', '00:00')}",
            (25, 115),
            (0, 255, 255)
        )

        draw_text(
            frame,
            f"Target: {result.get('target_duration', 60)} seconds",
            (280, 115)
        )

        draw_text(
            frame,
            f"Progress: {result.get('progress', 0)}%",
            (25, 150),
            (0, 255, 0)
        )

        draw_text(
            frame,
            f"Posture Score: {result.get('posture_score', 0)}",
            (280, 150)
        )

    else:

        draw_text(
            frame,
            f"Repetitions: {result.get('counter', 0)}",
            (25, 120),
            (0, 255, 0),
            0.8
        )

        if exercise_name == "Lunges":
            draw_text(
                frame,
                f"Left: {result.get('left_counter', 0)}",
                (280, 120)
            )

            draw_text(
                frame,
                f"Right: {result.get('right_counter', 0)}",
                (450, 120)
            )

        draw_text(
            frame,
            f"Stage: {result.get('stage', result.get('status', 'START'))}",
            (25, 155)
        )

    feedback = result.get("feedback", "Position yourself in front of camera")

    draw_text(
        frame,
        f"Feedback: {feedback}",
        (25, height - 55),
        (0, 255, 0),
        0.65
    )

    draw_text(
        frame,
        "R: Reset    ESC: Exit",
        (25, height - 20),
        (255, 255, 255),
        0.5
    )

    return frame


def run_application():

    selected = select_exercise()

    if selected is None:
        print("\n[INFO] Application closed.")
        return

    exercise_name, exercise_key, detector_class = selected

    print(f"\n[INFO] Selected exercise: {exercise_name}")

    camera = Camera()
    pose_detector = None

    try:

        # Initialize exercise components
        exercise_detector = detector_class()
        angle_calculator = AngleCalculator()

        # Initialize MediaPipe
        pose_detector = MediaPipeDetector()

        # Connect camera
        camera.start()

        cv2.namedWindow(
            "AI Fitness Posture Assistant",
            cv2.WINDOW_NORMAL
        )

        print("\n[SUCCESS] Application started!")
        print("[INFO] Press R to reset.")
        print("[INFO] Press ESC to exit.\n")

        while True:

            frame = camera.read_frame()

            if frame is None:
                print("[ERROR] Unable to read camera frame.")
                break

            # Detect body landmarks
            results = pose_detector.detect(frame)

            landmarks = pose_detector.get_landmarks(results)

            # Draw detected pose
            frame = pose_detector.draw_landmarks(frame, results)

            # Default result when pose is not detected
            result = {
                "counter": getattr(exercise_detector, "counter", 0),
                "stage": "NOT DETECTED",
                "feedback": "Keep your full body visible"
            }

            if landmarks is not None:

                if exercise_key == "jumping_jacks":

                    # Jumping Jacks uses raw MediaPipe landmarks
                    result = exercise_detector.analyze(landmarks)

                else:

                    # Validate required body landmarks
                    is_visible = angle_calculator.validate_exercise_visibility(
                        landmarks,
                        exercise_key
                    )

                    if is_visible:

                        # Calculate exercise-specific joint angles
                        angles = angle_calculator.get_exercise_angles(
                            landmarks,
                            exercise_key
                        )

                        if angles is not None:
                            result = exercise_detector.analyze(angles)

                    else:

                        result["feedback"] = (
                            "Keep the required body parts visible"
                        )

            # Display FPS and dashboard
            fps = camera.calculate_fps()

            frame = draw_dashboard(
                frame,
                exercise_name,
                result,
                fps
            )

            cv2.imshow(
                "AI Fitness Posture Assistant",
                frame
            )

            key = cv2.waitKey(1) & 0xFF

            if key == 27:
                print("\n[INFO] Exit requested.")
                break

            elif key == ord("r") or key == ord("R"):

                exercise_detector.reset()

                print("[INFO] Exercise counter/timer reset.")

    except Exception as error:

        print(f"\n[ERROR] Application failed: {error}")

    finally:

        camera.release()

        if pose_detector is not None:
            pose_detector.close()

        print("[INFO] All resources released.")


if __name__ == "__main__":
    run_application()