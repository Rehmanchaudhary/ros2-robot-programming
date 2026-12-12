#!/usr/bin/env python3
"""Lab 2 subscriber: listens to the robot_news topic."""
import rclpy
from rclpy.executors import ExternalShutdownException
from example_interfaces.msg import String
from rclpy.node import Node


class SmartphoneNode(Node):
    """Print every message received on robot_news."""

    def __init__(self):
        super().__init__('smartphone')
        self.subscriber_ = self.create_subscription(
            String, 'robot_news', self.callback_robot_news, 10)
        self.get_logger().info('Smartphone has been started')

    def callback_robot_news(self, msg):
        self.get_logger().info(msg.data)


def main(args=None):
    rclpy.init(args=args)
    node = SmartphoneNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
