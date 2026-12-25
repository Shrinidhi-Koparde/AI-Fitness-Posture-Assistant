import unittest

from src.analysis.angle_calculator import AngleCalculator


class TestAngleCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = AngleCalculator()

    # Test 1: Right angle (90 degrees)
    def test_right_angle(self):

        a = [0, 0]
        b = [0, 1]
        c = [1, 1]

        angle = self.calculator.calculate_angle(a, b, c)

        self.assertAlmostEqual(angle, 90.0, places=2)

    # Test 2: Straight angle (180 degrees)
    def test_straight_angle(self):

        a = [0, 0]
        b = [1, 0]
        c = [2, 0]

        angle = self.calculator.calculate_angle(a, b, c)

        self.assertAlmostEqual(angle, 180.0, places=2)

    # Test 3: Zero-length vector
    def test_invalid_points(self):

        a = [1, 1]
        b = [1, 1]
        c = [2, 2]

        angle = self.calculator.calculate_angle(a, b, c)

        self.assertIsNone(angle)

    # Test 4: Valid MediaPipe landmarks
    def test_joint_angle(self):

        landmarks = [
            {"x": 0.0, "y": 0.0, "visibility": 1.0},
            {"x": 0.0, "y": 1.0, "visibility": 1.0},
            {"x": 1.0, "y": 1.0, "visibility": 1.0}
        ]

        angle = self.calculator.calculate_joint_angle(
            landmarks, 0, 1, 2
        )

        self.assertAlmostEqual(angle, 90.0, places=2)

    # Test 5: Low visibility landmarks
    def test_low_visibility(self):

        landmarks = [
            {"x": 0.0, "y": 0.0, "visibility": 0.2},
            {"x": 0.0, "y": 1.0, "visibility": 1.0},
            {"x": 1.0, "y": 1.0, "visibility": 1.0}
        ]

        angle = self.calculator.calculate_joint_angle(
            landmarks, 0, 1, 2
        )

        self.assertIsNone(angle)


if __name__ == "__main__":
    unittest.main(verbosity=2)