class SquatDetector:

    def __init__(self):

        self.counter = 0
        self.stage = None

        self.knee_threshold_down = 100
        self.knee_threshold_up = 160

    def analyze(self, angles):

        left_knee = angles.get("LEFT_KNEE")
        right_knee = angles.get("RIGHT_KNEE")

        if left_knee is None and right_knee is None:

            return {
                "stage": self.stage or "UNKNOWN",
                "counter": self.counter,
                "knee_angle": None,
                "feedback": "Keep your knees visible"
            }

        # Use whichever reliable knee measurements are available
        valid_angles = [
            angle for angle in [left_knee, right_knee]
            if angle is not None
        ]

        knee_angle = sum(valid_angles) / len(valid_angles)

        feedback = "Good movement"

        # Squat DOWN detection
        if knee_angle < self.knee_threshold_down:

            self.stage = "DOWN"
            feedback = "Squat detected - DOWN"

        # Squat UP detection
        elif knee_angle > self.knee_threshold_up:

            if self.stage == "DOWN":

                self.counter += 1
                feedback = "Good repetition!"

            self.stage = "UP"

        return {
            "stage": self.stage or "START",
            "counter": self.counter,
            "knee_angle": round(knee_angle, 2),
            "left_knee": left_knee,
            "right_knee": right_knee,
            "feedback": feedback
        }