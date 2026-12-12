#!/usr/bin/env python3
"""Lab 5: publish the custom RobotStatus message."""
import rclpy
from rclpy.executors import ExternalShutdownException
from my_robot_interfaces.msg import RobotStatus
from rclpy.node import Node


class RobotStatusPublisherNode(Node):
    """Publish robot name, battery and moving state every second."""

    def __init__(self):
        super().__init__('robot_status_publisher')
        self.publisher_ = self.create_publisher(
            RobotStatus, 'robot_status', 10)
        self.battery_ = 100.0
        self.timer_ = self.create_timer(1.0, self.publish_status)
        self.get_logger().info('Robot status publisher has been started')

    def publish_status(self):
        msg = RobotStatus()
        msg.robot_name = 'LIMO'
        msg.battery_percent = self.battery_
        msg.is_moving = True
        self.publisher_.publish(msg)
        self.get_logger().info(
            f'{msg.robot_name} battery={msg.battery_percent:.1f}% '
            f'moving={msg.is_moving}')
        self.battery_ = max(0.0, self.battery_ - 0.5)


def main(args=None):
    rclpy.init(args=args)
    node = RobotStatusPublisherNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
