import time


class SitUpDetector:

    def __init__(self):

        # Repetition tracking
        self.counter = 0

        self.stage = "DOWN"

        # Hip angle thresholds
        self.up_threshold = 110

        self.down_threshold = 145

        # Rep validation
        self.min_rep_interval = 0.5

        self.last_rep_time = 0

        # Quality tracking
        self.quality_score = 0

        self.total_quality = 0

        self.best_quality = 0

        self.feedback = "Get into starting position"

    # ==================================================
    # MAIN ANALYSIS
    # ==================================================

    def analyze(self, angles):

        current_time = time.monotonic()

        left = angles.get("LEFT_HIP")

        right = angles.get("RIGHT_HIP")

        valid_angles = [
            angle for angle in [left, right]
            if angle is not None
        ]

        if not valid_angles:

            return self._result(
                "NOT_DETECTED",
                "Keep your hip and shoulder visible",
                None,
                left,
                right
            )

        # ----------------------------------------------
        # HIP ANGLE
        # ----------------------------------------------

        hip_angle = sum(valid_angles) / len(valid_angles)

        feedback = "Maintain controlled movement"

        # ----------------------------------------------
        # UPWARD MOVEMENT
        # ----------------------------------------------

        if hip_angle < self.up_threshold:

            if self.stage == "DOWN":

                self.stage = "UP"

                feedback = "Sit-up position detected"

            else:

                feedback = "Hold the upward position"

        # ----------------------------------------------
        # DOWNWARD MOVEMENT
        # ----------------------------------------------

        elif hip_angle > self.down_threshold:

            if self.stage == "UP":

                if current_time - self.last_rep_time >= self.min_rep_interval:

                    self.counter += 1

                    self.last_rep_time = current_time

                    feedback = "Good repetition completed!"

                else:

                    feedback = "Slow down and control your movement"

                self.stage = "DOWN"

            else:

                feedback = "Prepare for the next repetition"

        # ----------------------------------------------
        # INCOMPLETE MOVEMENT
        # ----------------------------------------------

        else:

            if self.stage == "DOWN":

                feedback = "Lift your upper body a little more"

            else:

                feedback = "Return to the starting position"

        # ----------------------------------------------
        # QUALITY SCORE
        # ----------------------------------------------

        ideal_angle = 95

        deviation = abs(
            hip_angle - ideal_angle
        )

        self.quality_score = max(
            0,
            min(
                100,
                int(100 - deviation * 2)
            )
        )

        if self.counter > 0:

            self.total_quality = (
                self.total_quality + self.quality_score
            )

            self.best_quality = max(
                self.best_quality,
                self.quality_score
            )

        return self._result(
            "ACTIVE",
            feedback,
            hip_angle,
            left,
            right
        )

    # ==================================================
    # RESULT
    # ==================================================

    def _result(
        self,
        status,
        feedback,
        hip_angle,
        left,
        right
    ):

        average_quality = (
            self.total_quality / self.counter
            if self.counter > 0 else 0
        )

        return {

            "exercise": "SITUP",

            "status": status,

            "counter": self.counter,

            "stage": self.stage,

            "hip_angle": round(hip_angle, 2)
            if hip_angle is not None else None,

            "left_hip": left,

            "right_hip": right,

            "quality_score": self.quality_score,

            "average_quality": round(average_quality, 2),

            "best_quality": self.best_quality,

            "feedback": feedback

        }

    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.counter = 0

        self.stage = "DOWN"

        self.last_rep_time = 0

        self.quality_score = 0

        self.total_quality = 0

        self.best_quality = 0

        self.feedback = "Get into starting position"