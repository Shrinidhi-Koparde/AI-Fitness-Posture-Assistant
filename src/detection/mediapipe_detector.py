import cv2
import mediapipe as mp

from mediapipe.framework.formats import landmark_pb2


class MediaPipeDetector:

    def __init__(self):

        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils

        # Temporal smoothing configuration
        self.smoothing_factor = 0.35
        self.smoothed_landmarks = None

        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            smooth_landmarks=True,
            enable_segmentation=False,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )

        print("[INFO] MediaPipe initialized successfully!")

    def detect(self, frame):

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = self.pose.process(rgb_frame)

        return results

    def smooth_pose_landmarks(self, results):

        if not results.pose_landmarks:

            self.smoothed_landmarks = None
            return None

        current = results.pose_landmarks

        # First detection: initialize smoothing state
        if self.smoothed_landmarks is None:

            self.smoothed_landmarks = (
                landmark_pb2.NormalizedLandmarkList()
            )

            self.smoothed_landmarks.CopyFrom(current)

            return self.smoothed_landmarks

        alpha = self.smoothing_factor

        # Smooth each landmark across consecutive frames
        for index, landmark in enumerate(current.landmark):

            previous = self.smoothed_landmarks.landmark[index]

            previous.x = (
                alpha * landmark.x +
                (1 - alpha) * previous.x
            )

            previous.y = (
                alpha * landmark.y +
                (1 - alpha) * previous.y
            )

            previous.z = (
                alpha * landmark.z +
                (1 - alpha) * previous.z
            )

            previous.visibility = landmark.visibility

        return self.smoothed_landmarks

    def draw_landmarks(self, frame, results):

        smoothed = self.smooth_pose_landmarks(results)

        if smoothed is not None:

            self.mp_drawing.draw_landmarks(
                frame,
                smoothed,
                self.mp_pose.POSE_CONNECTIONS
            )

        return frame

    def get_landmarks(self, results):

        # Use the same smoothed points for exercise calculations
        if self.smoothed_landmarks is None:

            return None

        landmarks = []

        for landmark in self.smoothed_landmarks.landmark:

            landmarks.append({
                "x": landmark.x,
                "y": landmark.y,
                "z": landmark.z,
                "visibility": landmark.visibility
            })

        return landmarks

    def close(self):

        self.pose.close()

        self.smoothed_landmarks = None

        print("[INFO] MediaPipe resources released.")