"""Unit tests for the Lab 7 controller maths."""
import math

from my_py_pkg.turtle_math import compute_velocity, normalize_angle


def test_normalize_angle():
    assert abs(normalize_angle(3 * math.pi) - math.pi) < 1e-6
    assert abs(normalize_angle(0.5) - 0.5) < 1e-6


def test_compute_velocity_straight_ahead():
    linear_x, angular_z, distance = compute_velocity(
        5.5, 5.5, 0.0, 8.5, 5.5)
    assert abs(distance - 3.0) < 1e-6
    assert linear_x > 0
    assert abs(angular_z) < 1e-6


def test_compute_velocity_at_target():
    linear_x, angular_z, distance = compute_velocity(
        8.0, 8.0, 0.0, 8.0, 8.0)
    assert distance == 0.0
    assert linear_x == 0.0
