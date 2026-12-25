class LungeDetector:

    def __init__(self):

        # Repetition tracking
        self.counter = 0
        self.left_counter = 0
        self.right_counter = 0

        # Independent leg states
        self.leg_states = {
            "LEFT": "READY",
            "RIGHT": "READY"
        }

        self.active_leg = None

        # Angle thresholds
        self.down_threshold = 105
        self.up_threshold = 155

        # Movement quality
        self.ideal_depth = 90
        self.depth_tolerance = 15

        # Rep validation
        self.min_rep_interval = 0.5
        self.last_rep_time = 0

        # Performance
        self.quality_score = 0
        self.feedback = "Stand straight to begin"

    # ==================================================
    # MAIN ANALYSIS
    # ==================================================

    def analyze(self, angles):

        import time

        current_time = time.monotonic()

        left = angles.get("LEFT_KNEE")
        right = angles.get("RIGHT_KNEE")

        feedback = "Maintain your balance"

        valid_angles = {
            "LEFT": left,
            "RIGHT": right
        }

        valid_angles = {
            leg: angle
            for leg, angle in valid_angles.items()
            if angle is not None
        }

        if not valid_angles:

            return self._result(
                "NOT_DETECTED",
                "Keep your knees visible",
                None,
                left,
                right
            )

        # Identify the most bent knee
        active_leg = min(
            valid_angles,
            key=valid_angles.get
        )

        knee_angle = valid_angles[active_leg]

        self.active_leg = active_leg

        state = self.leg_states[active_leg]

        # ----------------------------------------------
        # DOWNWARD MOVEMENT
        # ----------------------------------------------

        if knee_angle < self.down_threshold:

            if state == "READY":

                self.leg_states[active_leg] = "DOWN"

                feedback = f"{active_leg} leg: Lunge detected"

            elif state == "DOWN":

                feedback = "Good depth! Maintain your balance"

        # ----------------------------------------------
        # UPWARD MOVEMENT
        # ----------------------------------------------

        elif knee_angle > self.up_threshold:

            if state == "DOWN":

                if current_time - self.last_rep_time >= self.min_rep_interval:

                    self.counter += 1

                    if active_leg == "LEFT":
                        self.left_counter += 1
                    else:
                        self.right_counter += 1

                    self.last_rep_time = current_time

                    feedback = f"{active_leg} lunge completed!"

                else:

                    feedback = "Move slowly and maintain control"

                self.leg_states[active_leg] = "READY"

            else:

                feedback = "Ready for the next lunge"

        # ----------------------------------------------
        # MOVEMENT DEPTH FEEDBACK
        # ----------------------------------------------

        elif state == "DOWN":

            feedback = "Bend your knee a little more"

        # ----------------------------------------------
        # FORM QUALITY
        # ----------------------------------------------

        depth_score = max(
            0,
            min(
                100,
                int(100 - abs(knee_angle - self.ideal_depth) * 2)
            )
        )

        self.quality_score = depth_score

        return self._result(
            "ACTIVE",
            feedback,
            knee_angle,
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
        knee_angle,
        left,
        right
    ):

        return {

            "exercise": "LUNGE",

            "status": status,

            "counter": self.counter,

            "left_counter": self.left_counter,

            "right_counter": self.right_counter,

            "active_leg": self.active_leg,

            "left_knee": left,

            "right_knee": right,

            "knee_angle": round(knee_angle, 2)
            if knee_angle is not None else None,

            "left_stage": self.leg_states["LEFT"],

            "right_stage": self.leg_states["RIGHT"],

            "quality_score": self.quality_score,

            "feedback": feedback

        }

    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.counter = 0

        self.left_counter = 0

        self.right_counter = 0

        self.leg_states = {
            "LEFT": "READY",
            "RIGHT": "READY"
        }

        self.active_leg = None

        self.last_rep_time = 0

        self.quality_score = 0

        self.feedback = "Stand straight to begin"