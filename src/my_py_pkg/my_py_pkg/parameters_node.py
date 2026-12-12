#!/usr/bin/env python3
"""Lab 5 parameters: YAML values plus live updates with a callback."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rcl_interfaces.msg import SetParametersResult
from rclpy.node import Node


class ParametersNode(Node):
    """Print robot settings; settings can change while it runs."""

    def __init__(self):
        super().__init__('parameters_node')
        self.declare_parameter('robot_name', 'LIMO')
        self.declare_parameter('publish_period', 1.0)
        self.declare_parameter('led_brightness', 128)
        self.robot_name_ = self.get_parameter('robot_name').value
        self.led_brightness_ = self.get_parameter('led_brightness').value
        period = self.get_parameter('publish_period').value
        self.timer_ = self.create_timer(period, self.timer_callback)
        self.add_on_set_parameters_callback(self.parameters_callback)
        self.get_logger().info(
            f'Parameters node started: robot_name={self.robot_name_} '
            f'led_brightness={self.led_brightness_}')

    def timer_callback(self):
        self.get_logger().info(
            f'Robot {self.robot_name_} LED brightness '
            f'{self.led_brightness_}')

    def parameters_callback(self, params):
        """Accept live changes, but reject a bad brightness value."""
        for param in params:
            if param.name == 'led_brightness':
                if not 0 <= param.value <= 255:
                    return SetParametersResult(
                        successful=False,
                        reason='led_brightness must be 0 to 255')
                self.led_brightness_ = param.value
            elif param.name == 'robot_name':
                self.robot_name_ = param.value
            elif param.name == 'publish_period':
                if param.value <= 0:
                    return SetParametersResult(
                        successful=False,
                        reason='publish_period must be greater than 0')
                self.timer_.cancel()
                self.timer_ = self.create_timer(
                    param.value, self.timer_callback)
            self.get_logger().info(
                f'Parameter changed: {param.name} = {param.value}')
        return SetParametersResult(successful=True)


def main(args=None):
    rclpy.init(args=args)
    node = ParametersNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
