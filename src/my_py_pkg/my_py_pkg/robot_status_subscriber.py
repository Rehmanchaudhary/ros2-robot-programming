#!/usr/bin/env python3
"""Lab 5: subscribe to the custom RobotStatus message."""
import rclpy
from rclpy.executors import ExternalShutdownException
from my_robot_interfaces.msg import RobotStatus
from rclpy.node import Node


class RobotStatusSubscriberNode(Node):
    """Print every RobotStatus message received."""

    def __init__(self):
        super().__init__('robot_status_subscriber')
        self.subscriber_ = self.create_subscription(
            RobotStatus, 'robot_status', self.callback_status, 10)
        self.get_logger().info('Robot status subscriber has been started')

    def callback_status(self, msg):
        self.get_logger().info(
            f'Received: {msg.robot_name} '
            f'battery={msg.battery_percent:.1f}% moving={msg.is_moving}')


def main(args=None):
    rclpy.init(args=args)
    node = RobotStatusSubscriberNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
