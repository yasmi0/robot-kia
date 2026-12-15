import unittest

from firmware.pid import PIDController


class TestPIDController(unittest.TestCase):

    def test_proportional_control(self):
        pid = PIDController(2.0, 0.0, 0.0)

        output = pid.update(10, 5, 0.1)

        self.assertAlmostEqual(output, 10.0)

    def test_output_saturation(self):
        pid = PIDController(10.0, 0.0, 0.0)

        output = pid.update(100, 0, 0.1)

        self.assertEqual(output, 100.0)

    def test_invalid_dt(self):
        pid = PIDController(1.0, 0.0, 0.0)

        with self.assertRaises(ValueError):
            pid.update(10, 0, 0)


if __name__ == "__main__":
    unittest.main()