import unittest

from src.exercises.squat import SquatDetector


class TestSquatDetector(unittest.TestCase):

    def setUp(self):
        self.squat = SquatDetector()

    def test_initial_state(self):

        self.assertEqual(self.squat.counter, 0)

    def test_squat_down(self):

        result = self.squat.analyze({
            "LEFT_KNEE": 90,
            "RIGHT_KNEE": 95
        })

        self.assertEqual(result["stage"], "DOWN")

    def test_complete_squat(self):

        self.squat.analyze({
            "LEFT_KNEE": 90,
            "RIGHT_KNEE": 95
        })

        result = self.squat.analyze({
            "LEFT_KNEE": 170,
            "RIGHT_KNEE": 175
        })

        self.assertEqual(result["counter"], 1)

    def test_multiple_squats(self):

        for _ in range(3):

            self.squat.analyze({
                "LEFT_KNEE": 90,
                "RIGHT_KNEE": 95
            })

            self.squat.analyze({
                "LEFT_KNEE": 170,
                "RIGHT_KNEE": 175
            })

        self.assertEqual(self.squat.counter, 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)