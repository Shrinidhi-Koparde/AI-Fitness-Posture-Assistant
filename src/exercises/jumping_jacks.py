class JumpingJacksDetector:

    def __init__(self):
        self.counter = 0
        self.stage = "CLOSED"

        self.visibility_threshold = 0.5
        self.arm_spread_threshold = 0.08
        self.open_leg_ratio = 1.2
        self.closed_leg_ratio = 1.1

    def analyze(self, landmarks):

        required = [11, 12, 15, 16, 27, 28]

        if landmarks is None or len(landmarks) <= max(required):
            return self._result("Keep your full body visible")

        # Check landmark visibility
        for index in required:
            if landmarks[index].get("visibility", 0) < self.visibility_threshold:
                return self._result("Keep your arms and legs visible")

        # Extract landmarks
        left_shoulder = landmarks[11]
        right_shoulder = landmarks[12]

        left_wrist = landmarks[15]
        right_wrist = landmarks[16]

        left_ankle = landmarks[27]
        right_ankle = landmarks[28]

        # Calculate shoulder and ankle width
        shoulder_width = abs(
            left_shoulder["x"] - right_shoulder["x"]
        )

        if shoulder_width < 0.001:
            return self._result("Face the camera clearly")

        ankle_width = abs(
            left_ankle["x"] - right_ankle["x"]
        )

        arm_spread = abs(
            left_wrist["x"] - right_wrist["x"]
        )

        leg_spread_ratio = ankle_width / shoulder_width

        # Check whether both wrists are above shoulders
        wrists_above_shoulders = (
            left_wrist["y"] < left_shoulder["y"] and
            right_wrist["y"] < right_shoulder["y"]
        )

        # Open position
        is_open = (
            wrists_above_shoulders and
            arm_spread > shoulder_width + self.arm_spread_threshold and
            leg_spread_ratio > self.open_leg_ratio
        )

        # Closed position
        is_closed = (
            not wrists_above_shoulders and
            leg_spread_ratio < self.closed_leg_ratio
        )

        feedback = "Good movement"

        if is_open:
            self.stage = "OPEN"
            feedback = "Jumping jack - OPEN"

        elif is_closed:

            if self.stage == "OPEN":
                self.counter += 1
                feedback = "Good repetition!"

            self.stage = "CLOSED"

        return {
            "stage": self.stage,
            "counter": self.counter,
            "feedback": feedback
        }

    def _result(self, feedback):
        return {
            "stage": self.stage,
            "counter": self.counter,
            "feedback": feedback
        }

    def reset(self):
        self.counter = 0
        self.stage = "CLOSED"