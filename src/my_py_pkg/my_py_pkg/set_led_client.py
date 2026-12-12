#!/usr/bin/env python3
"""Lab 5: custom SetLed service client."""
import rclpy
from rclpy.executors import ExternalShutdownException
from my_robot_interfaces.srv import SetLed
from rclpy.node import Node


class SetLedClientNode(Node):
    """Ask the server to turn the LED on at brightness 200."""

    def __init__(self):
        super().__init__('set_led_client')
        self.client_ = self.create_client(SetLed, 'set_led')
        while not self.client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn('Waiting for set_led service...')
        request = SetLed.Request()
        request.led_on = True
        request.brightness = 200
        self.future_ = self.client_.call_async(request)

    def callback_result(self, future):
        response = future.result()
        self.get_logger().info(
            f'success={response.success} message="{response.message}"')


def main(args=None):
    rclpy.init(args=args)
    node = SetLedClientNode()
    try:
        rclpy.spin_until_future_complete(node, node.future_)
        node.callback_result(node.future_)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
