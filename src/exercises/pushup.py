class PushUpDetector:

    def __init__(self):

        self.counter = 0
        self.stage = None

        self.elbow_threshold_down = 100
        self.elbow_threshold_up = 160

    def analyze(self, angles):

        left_elbow = angles.get("LEFT_ELBOW")
        right_elbow = angles.get("RIGHT_ELBOW")

        if left_elbow is None and right_elbow is None:

            return {
                "stage": self.stage or "UNKNOWN",
                "counter": self.counter,
                "elbow_angle": None,
                "feedback": "Keep your arms visible"
            }

        valid_angles = [
            angle for angle in [left_elbow, right_elbow]
            if angle is not None
        ]

        elbow_angle = sum(valid_angles) / len(valid_angles)

        feedback = "Good movement"

        # Detect downward movement
        if elbow_angle < self.elbow_threshold_down:

            self.stage = "DOWN"
            feedback = "Push-up DOWN detected"

        # Detect upward movement
        elif elbow_angle > self.elbow_threshold_up:

            if self.stage == "DOWN":

                self.counter += 1
                feedback = "Good repetition!"

            self.stage = "UP"

        return {
            "stage": self.stage or "START",
            "counter": self.counter,
            "elbow_angle": round(elbow_angle, 2),
            "left_elbow": left_elbow,
            "right_elbow": right_elbow,
            "feedback": feedback
        }