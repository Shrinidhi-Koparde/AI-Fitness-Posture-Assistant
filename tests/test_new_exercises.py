import unittest

from src.exercises.jumping_jacks import JumpingJacksDetector


class TestJumpingJacks(unittest.TestCase):

    def setUp(self):
        self.detector = JumpingJacksDetector()

    def make_landmarks(self, opened):

        landmarks = [
            {
                "x": 0.5,
                "y": 0.5,
                "visibility": 1.0
            }
            for _ in range(33)
        ]

        # Shoulder positions
        landmarks[11]["x"], landmarks[11]["y"] = 0.4, 0.4
        landmarks[12]["x"], landmarks[12]["y"] = 0.6, 0.4

        if opened:

            # Arms raised and spread
            landmarks[15]["x"], landmarks[15]["y"] = 0.2, 0.1
            landmarks[16]["x"], landmarks[16]["y"] = 0.8, 0.1

            # Legs spread
            landmarks[27]["x"] = 0.2
            landmarks[28]["x"] = 0.8

        else:

            # Arms lowered BELOW shoulder level
            landmarks[15]["x"], landmarks[15]["y"] = 0.4, 0.6
            landmarks[16]["x"], landmarks[16]["y"] = 0.6, 0.6

            # Legs together
            landmarks[27]["x"] = 0.4
            landmarks[28]["x"] = 0.6

        return landmarks

    def test_initial_state(self):

        self.assertEqual(self.detector.counter, 0)
        self.assertEqual(self.detector.stage, "CLOSED")

    def test_open_position(self):

        result = self.detector.analyze(
            self.make_landmarks(True)
        )

        self.assertEqual(result["stage"], "OPEN")
        self.assertEqual(result["counter"], 0)

    def test_complete_jumping_jack(self):

        self.detector.analyze(
            self.make_landmarks(True)
        )

        result = self.detector.analyze(
            self.make_landmarks(False)
        )

        self.assertEqual(result["counter"], 1)
        self.assertEqual(result["stage"], "CLOSED")

    def test_multiple_jumping_jacks(self):

        for _ in range(3):

            self.detector.analyze(
                self.make_landmarks(True)
            )

            self.detector.analyze(
                self.make_landmarks(False)
            )

        self.assertEqual(self.detector.counter, 3)

    def test_missing_landmarks(self):

        result = self.detector.analyze(None)

        self.assertEqual(result["counter"], 0)
        self.assertIn("visible", result["feedback"])

    def test_reset(self):

        self.detector.analyze(
            self.make_landmarks(True)
        )

        self.detector.analyze(
            self.make_landmarks(False)
        )

        self.detector.reset()

        self.assertEqual(self.detector.counter, 0)
        self.assertEqual(self.detector.stage, "CLOSED")


if __name__ == "__main__":
    unittest.main(verbosity=2)