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

    def test_integral_control(self):
        pid = PIDController(0.0, 1.0, 0.0)

        output = pid.update(2, 0, 0.5)

        self.assertAlmostEqual(output, 1.0)

    def test_anti_windup_upper(self):
        pid = PIDController(
            kp=2.0,
            ki=1.0,
            kd=0.0,
            output_min=-10.0,
            output_max=10.0
        )

        for _ in range(100):
            output = pid.update(100, 0, 0.1)

        self.assertEqual(output, 10.0)
        self.assertAlmostEqual(pid.integral, 0.0)

    def test_anti_windup_lower(self):
        pid = PIDController(
            kp=2.0,
            ki=1.0,
            kd=0.0,
            output_min=-10.0,
            output_max=10.0
        )

        for _ in range(100):
            output = pid.update(-100, 0, 0.1)

        self.assertEqual(output, -10.0)
        self.assertAlmostEqual(pid.integral, 0.0)

    def test_recovery_from_saturation(self):
        pid = PIDController(
            kp=2.0,
            ki=1.0,
            kd=0.0,
            output_min=-10.0,
            output_max=10.0
        )

        for _ in range(100):
            pid.update(100, 0, 0.1)

        output = pid.update(0, 0, 0.1)

        self.assertAlmostEqual(output, 0.0)

    def test_invalid_dt_nan(self):
        pid = PIDController(
            kp=1.0,
            ki=1.0,
            kd=1.0
        )

        with self.assertRaises(ValueError):
            pid.update(10, 0, float("nan"))

    def test_invalid_dt_infinity(self):
        pid = PIDController(
            kp=1.0,
            ki=1.0,
            kd=1.0
        )

        with self.assertRaises(ValueError):
            pid.update(10, 0, float("inf"))

    def test_invalid_dt_negative_infinity(self):
        pid = PIDController(
            kp=1.0,
            ki=1.0,
            kd=1.0
        )

        with self.assertRaises(ValueError):
            pid.update(10, 0, float("-inf"))

if __name__ == "__main__":
    unittest.main()