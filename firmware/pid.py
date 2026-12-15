import math

class PIDController:
    def __init__(
        self,
        kp,
        ki,
        kd,
        output_min=-100.0,
        output_max=100.0
    ):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.output_min = output_min
        self.output_max = output_max

        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):

        # Validasi sampling time
        if not math.isfinite(dt) or dt <= 0:
            raise ValueError(
                "dt must be finite and greater than zero"
            )

        # Menghitung error
        error = setpoint - measurement

        # Komponen proportional
        proportional = self.kp * error

        # Komponen derivative
        derivative = self.kd * (
            error - self.previous_error
        ) / dt

        # Kandidat nilai integral
        candidate_integral = self.integral + error * dt

        # Kandidat keluaran PID
        candidate_output = (
            proportional
            + self.ki * candidate_integral
            + derivative
        )

        # Perubahan kontribusi integral
        integral_change = self.ki * error * dt

        # Deteksi kondisi windup
        upper_windup = (
            candidate_output > self.output_max
            and integral_change > 0
        )

        lower_windup = (
            candidate_output < self.output_min
            and integral_change < 0
        )

        # Conditional integration
        if not (upper_windup or lower_windup):
            self.integral = candidate_integral

        # Menghitung keluaran PID
        output = (
            proportional
            + self.ki * self.integral
            + derivative
        )

        # Membatasi keluaran
        output = max(
            self.output_min,
            min(self.output_max, output)
        )

        self.previous_error = error

        return output