#!/usr/bin/env python3
"""Lab 5: custom SetLed service server."""
import rclpy
from rclpy.executors import ExternalShutdownException
from my_robot_interfaces.srv import SetLed
from rclpy.node import Node


class SetLedServerNode(Node):
    """Remember the LED state and answer set_led requests."""

    def __init__(self):
        super().__init__('set_led_server')
        self.led_on_ = False
        self.brightness_ = 0
        self.server_ = self.create_service(
            SetLed, 'set_led', self.callback_set_led)
        self.get_logger().info('Set LED server has been started')

    def callback_set_led(self, request, response):
        if not 0 <= request.brightness <= 255:
            response.success = False
            response.message = 'Brightness must be between 0 and 255'
            return response
        self.led_on_ = request.led_on
        self.brightness_ = request.brightness if request.led_on else 0
        response.success = True
        response.message = (
            f'LED on={self.led_on_} brightness={self.brightness_}')
        self.get_logger().info(response.message)
        return response


def main(args=None):
    rclpy.init(args=args)
    node = SetLedServerNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
