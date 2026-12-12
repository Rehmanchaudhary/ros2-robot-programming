"""Lab 7 maths, kept separate so it can be tested without turtlesim."""
import math


def normalize_angle(angle):
    """Bring an angle into the range -pi to pi."""
    while angle > math.pi:
        angle -= 2.0 * math.pi
    while angle < -math.pi:
        angle += 2.0 * math.pi
    return angle


def compute_velocity(x, y, theta, target_x, target_y,
                     linear_gain=0.5, angular_gain=4.0):
    """Return (linear_x, angular_z, distance) to drive to a target."""
    dx = target_x - x
    dy = target_y - y
    distance = math.sqrt(dx * dx + dy * dy)
    angle_to_target = math.atan2(dy, dx)
    angle_error = normalize_angle(angle_to_target - theta)
    linear_x = linear_gain * distance
    angular_z = angular_gain * angle_error
    # Simple speed limits, so the turtle does not move too fast.
    linear_x = min(linear_x, 2.0)
    angular_z = max(-2.0, min(angular_z, 2.0))
    return linear_x, angular_z, distance
