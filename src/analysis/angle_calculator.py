import math
import numpy as np


class AngleCalculator:

    def __init__(self, visibility_threshold=0.5):

        self.visibility_threshold = visibility_threshold

        # MediaPipe Pose landmark indices
        self.joints = {

            # -----------------------------
            # ELBOW ANGLES - PUSHUPS
            # -----------------------------

            "LEFT_ELBOW": (11, 13, 15),
            "RIGHT_ELBOW": (12, 14, 16),

            # -----------------------------
            # SHOULDER ANGLES
            # -----------------------------

            "LEFT_SHOULDER": (13, 11, 23),
            "RIGHT_SHOULDER": (14, 12, 24),

            # -----------------------------
            # HIP ANGLES - SITUPS
            # -----------------------------

            "LEFT_HIP": (11, 23, 25),
            "RIGHT_HIP": (12, 24, 26),

            # -----------------------------
            # KNEE ANGLES - SQUATS / LUNGES
            # -----------------------------

            "LEFT_KNEE": (23, 25, 27),
            "RIGHT_KNEE": (24, 26, 28),

            # -----------------------------
            # BODY ALIGNMENT - PLANKS
            # -----------------------------

            "LEFT_BODY_ALIGNMENT": (11, 23, 27),
            "RIGHT_BODY_ALIGNMENT": (12, 24, 28)

        }

    # ==================================================
    # 1. BASIC ANGLE CALCULATION
    # ==================================================

    def calculate_angle(self, a, b, c):

        """
        Calculate angle ABC using three 2D points.

        a = First point
        b = Middle point (vertex)
        c = Third point

        Returns angle in degrees.
        """

        if a is None or b is None or c is None:
            return None

        try:

            a = np.array(a[:2], dtype=float)

            b = np.array(b[:2], dtype=float)

            c = np.array(c[:2], dtype=float)

            # Vectors from vertex B
            ba = a - b

            bc = c - b

            # Vector magnitudes
            magnitude_ba = np.linalg.norm(ba)

            magnitude_bc = np.linalg.norm(bc)

            # Avoid division by zero
            if magnitude_ba < 1e-8 or magnitude_bc < 1e-8:
                return None

            # Cosine of angle
            cosine_angle = np.dot(
                ba,
                bc
            ) / (
                magnitude_ba * magnitude_bc
            )

            # Prevent floating-point errors
            cosine_angle = np.clip(
                cosine_angle,
                -1.0,
                1.0
            )

            angle = np.degrees(
                np.arccos(cosine_angle)
            )

            if not np.isfinite(angle):
                return None

            return float(angle)

        except (ValueError, TypeError, IndexError):
            return None

    # ==================================================
    # 2. LANDMARK EXTRACTION
    # ==================================================

    def get_point(self, landmarks, index):

        """
        Extract a landmark if its visibility is sufficient.
        """

        if landmarks is None:
            return None

        if index < 0 or index >= len(landmarks):
            return None

        landmark = landmarks[index]

        if landmark is None:
            return None

        visibility = landmark.get("visibility", 0)

        if visibility < self.visibility_threshold:
            return None

        x = landmark.get("x")

        y = landmark.get("y")

        if x is None or y is None:
            return None

        return (x, y)

    # ==================================================
    # 3. JOINT ANGLE CALCULATION
    # ==================================================

    def calculate_joint_angle(
        self,
        landmarks,
        point_a,
        point_b,
        point_c
    ):

        """
        Calculate a specific joint angle using
        MediaPipe landmark indices.
        """

        a = self.get_point(
            landmarks,
            point_a
        )

        b = self.get_point(
            landmarks,
            point_b
        )

        c = self.get_point(
            landmarks,
            point_c
        )

        if a is None or b is None or c is None:
            return None

        return self.calculate_angle(
            a,
            b,
            c
        )

    # ==================================================
    # 4. CALCULATE ALL EXERCISE ANGLES
    # ==================================================

    def calculate_all_angles(self, landmarks):

        """
        Calculate all supported exercise angles.

        Returns:
            Dictionary containing joint angles.
        """

        angles = {}

        for joint_name, indices in self.joints.items():

            angle = self.calculate_joint_angle(
                landmarks,
                indices[0],
                indices[1],
                indices[2]
            )

            angles[joint_name] = (
                round(angle, 2)
                if angle is not None
                else None
            )

        return angles

    # ==================================================
    # 5. EXERCISE-SPECIFIC ANGLES
    # ==================================================

    def calculate_squat_angles(self, landmarks):

        angles = self.calculate_all_angles(landmarks)

        return {

            "LEFT_KNEE": angles["LEFT_KNEE"],

            "RIGHT_KNEE": angles["RIGHT_KNEE"],

            "LEFT_HIP": angles["LEFT_HIP"],

            "RIGHT_HIP": angles["RIGHT_HIP"]

        }

    def calculate_pushup_angles(self, landmarks):

        angles = self.calculate_all_angles(landmarks)

        return {

            "LEFT_ELBOW": angles["LEFT_ELBOW"],

            "RIGHT_ELBOW": angles["RIGHT_ELBOW"],

            "LEFT_SHOULDER": angles["LEFT_SHOULDER"],

            "RIGHT_SHOULDER": angles["RIGHT_SHOULDER"]

        }

    def calculate_lunge_angles(self, landmarks):

        angles = self.calculate_all_angles(landmarks)

        return {

            "LEFT_KNEE": angles["LEFT_KNEE"],

            "RIGHT_KNEE": angles["RIGHT_KNEE"],

            "LEFT_HIP": angles["LEFT_HIP"],

            "RIGHT_HIP": angles["RIGHT_HIP"]

        }

    def calculate_plank_angles(self, landmarks):

        angles = self.calculate_all_angles(landmarks)

        return {

            "LEFT_BODY_ALIGNMENT":
                angles["LEFT_BODY_ALIGNMENT"],

            "RIGHT_BODY_ALIGNMENT":
                angles["RIGHT_BODY_ALIGNMENT"]

        }

    def calculate_situp_angles(self, landmarks):

        angles = self.calculate_all_angles(landmarks)

        return {

            "LEFT_HIP": angles["LEFT_HIP"],

            "RIGHT_HIP": angles["RIGHT_HIP"]

        }

    # ==================================================
    # 6. LANDMARK VISIBILITY CHECK
    # ==================================================

    def check_visibility(self, landmarks, indices):

        """
        Check whether required landmarks are visible.
        """

        if landmarks is None:
            return False

        for index in indices:

            if self.get_point(landmarks, index) is None:
                return False

        return True

    # ==================================================
    # 7. EXERCISE VISIBILITY VALIDATION
    # ==================================================

    def validate_exercise_visibility(
        self,
        landmarks,
        exercise
    ):

        required_landmarks = {

            "squat": [23, 25, 27, 24, 26, 28],

            "pushup": [11, 13, 15, 12, 14, 16],

            "lunge": [23, 25, 27, 24, 26, 28],

            "plank": [11, 23, 27, 12, 24, 28],

            "situp": [11, 23, 25, 12, 24, 26]

        }

        exercise = exercise.lower()

        if exercise not in required_landmarks:
            return False

        return self.check_visibility(
            landmarks,
            required_landmarks[exercise]
        )

    # ==================================================
    # 8. GET EXERCISE ANGLES
    # ==================================================

    def get_exercise_angles(self, landmarks, exercise):

        """
        Return only the angles required for a selected exercise.
        """

        exercise = exercise.lower()

        angle_functions = {

            "squat": self.calculate_squat_angles,

            "pushup": self.calculate_pushup_angles,

            "lunge": self.calculate_lunge_angles,

            "plank": self.calculate_plank_angles,

            "situp": self.calculate_situp_angles

        }

        if exercise not in angle_functions:
            raise ValueError(
                f"Unsupported exercise: {exercise}"
            )

        return angle_functions[exercise](landmarks)