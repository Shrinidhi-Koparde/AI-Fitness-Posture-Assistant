import time


class PlankDetector:

    def __init__(self, target_duration=60):

        # -------------------------------
        # Configuration
        # -------------------------------

        self.target_duration = target_duration

        # Ideal shoulder-hip-ankle angle
        self.ideal_alignment = 180

        # Maximum deviation from ideal angle
        self.good_tolerance = 12
        self.warning_tolerance = 22

        # Difference between left and right alignment
        self.symmetry_tolerance = 15

        # -------------------------------
        # Timer
        # -------------------------------

        self.total_time = 0.0
        self.last_update = None

        # -------------------------------
        # Plank State
        # -------------------------------

        self.is_planking = False
        self.status = "WAITING"

        self.feedback = "Get into plank position"

        # -------------------------------
        # Performance
        # -------------------------------

        self.posture_score = 0
        self.alignment = None

        self.left_alignment = None
        self.right_alignment = None

        self.form_errors = []

        self.completed = False

    # ==================================================
    # MAIN ANALYSIS FUNCTION
    # ==================================================

    def analyze(self, angles):

        current_time = time.monotonic()

        self.form_errors = []

        left = angles.get("LEFT_BODY_ALIGNMENT")
        right = angles.get("RIGHT_BODY_ALIGNMENT")

        self.left_alignment = left
        self.right_alignment = right

        # ----------------------------------------------
        # 1. Check landmark availability
        # ----------------------------------------------

        valid_angles = [
            angle for angle in [left, right]
            if angle is not None
        ]

        if not valid_angles:

            self.pause_timer()

            return self.get_result(
                "NOT_DETECTED",
                "Keep your full body visible to the camera"
            )

        # ----------------------------------------------
        # 2. Calculate body alignment
        # ----------------------------------------------

        self.alignment = sum(valid_angles) / len(valid_angles)

        deviation = abs(self.alignment - self.ideal_alignment)

        # ----------------------------------------------
        # 3. Check left-right symmetry
        # ----------------------------------------------

        if left is not None and right is not None:

            symmetry_difference = abs(left - right)

            if symmetry_difference > self.symmetry_tolerance:

                self.form_errors.append(
                    "Your body alignment is uneven"
                )

        # ----------------------------------------------
        # 4. Detect posture errors
        # ----------------------------------------------

        if deviation > self.warning_tolerance:

            if self.alignment < self.ideal_alignment:

                self.form_errors.append(
                    "Your hips are sagging - raise your hips"
                )

            else:

                self.form_errors.append(
                    "Your hips are too high - lower your hips"
                )

        elif deviation > self.good_tolerance:

            self.form_errors.append(
                "Adjust your body to maintain a straight line"
            )

        # ----------------------------------------------
        # 5. Calculate posture score
        # ----------------------------------------------

        self.posture_score = max(
            0,
            min(100, int(100 - (deviation * 4)))
        )

        if len(self.form_errors) > 1:

            self.posture_score = max(
                0,
                self.posture_score - 10
            )

        # ----------------------------------------------
        # 6. Classify posture
        # ----------------------------------------------

        if deviation <= self.good_tolerance:

            if (
                len(self.form_errors) == 0
                or (
                    len(self.form_errors) == 1
                    and "uneven" in self.form_errors[0]
                )
            ):

                self.status = "CORRECT"

                self.feedback = "Excellent! Maintain your plank"

                self.update_timer(current_time)

            else:

                self.status = "WARNING"

                self.feedback = self.form_errors[0]

                self.pause_timer()

        elif deviation <= self.warning_tolerance:

            self.status = "WARNING"

            self.feedback = self.form_errors[0]

            self.pause_timer()

        else:

            self.status = "INCORRECT"

            self.feedback = self.form_errors[0]

            self.pause_timer()

        # ----------------------------------------------
        # 7. Check target completion
        # ----------------------------------------------

        if self.total_time >= self.target_duration:

            self.completed = True

            self.status = "COMPLETED"

            self.feedback = "Target achieved! Plank completed."

        return self.get_result(
            self.status,
            self.feedback
        )

    # ==================================================
    # TIMER MANAGEMENT
    # ==================================================

    def update_timer(self, current_time):

        if self.last_update is not None:

            delta = current_time - self.last_update

            # Avoid counting unusually large frame gaps
            if 0 < delta < 0.25:

                self.total_time += delta

        self.last_update = current_time

        self.is_planking = True

    def pause_timer(self):

        self.last_update = None

        self.is_planking = False

    def reset(self):

        self.total_time = 0.0

        self.last_update = None

        self.is_planking = False

        self.status = "WAITING"

        self.feedback = "Get into plank position"

        self.posture_score = 0

        self.alignment = None

        self.left_alignment = None

        self.right_alignment = None

        self.form_errors = []

        self.completed = False

    # ==================================================
    # TIME FORMATTING
    # ==================================================

    def format_time(self, seconds):

        seconds = int(seconds)

        minutes = seconds // 60

        remaining_seconds = seconds % 60

        return f"{minutes:02d}:{remaining_seconds:02d}"

    # ==================================================
    # RESULT GENERATION
    # ==================================================

    def get_result(self, status, feedback):

        progress = min(
            100,
            int((self.total_time / self.target_duration) * 100)
        ) if self.target_duration > 0 else 0

        return {

            "exercise": "PLANK",

            "status": status,

            "is_planking": self.is_planking,

            "time": round(self.total_time, 2),

            "formatted_time": self.format_time(
                self.total_time
            ),

            "target_duration": self.target_duration,

            "progress": progress,

            "alignment": round(self.alignment, 2)
            if self.alignment is not None else None,

            "left_alignment": round(self.left_alignment, 2)
            if self.left_alignment is not None else None,

            "right_alignment": round(self.right_alignment, 2)
            if self.right_alignment is not None else None,

            "posture_score": self.posture_score,

            "form_errors": self.form_errors.copy(),

            "feedback": feedback,

            "completed": self.completed

        }