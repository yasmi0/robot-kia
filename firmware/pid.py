class PIDController:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.integral = 0.0
        self.previous_error = 0.0

    def update(self, setpoint, measurement, dt):
        if dt <= 0:
            raise ValueError("dt must be greater than zero")
            
        error = setpoint - measurement

        proportional = self.kp * error

        self.integral += error * dt
        integral = self.ki * self.integral

        derivative = self.kd * (
            error - self.previous_error
        ) / dt

        output = proportional + integral + derivative

        self.previous_error = error

        return output