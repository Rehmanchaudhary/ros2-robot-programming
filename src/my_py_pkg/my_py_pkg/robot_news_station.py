#!/usr/bin/env python3
"""Lab 2 publisher: sends robot news on the robot_news topic."""
import rclpy
from rclpy.executors import ExternalShutdownException
from example_interfaces.msg import String
from rclpy.node import Node


class RobotNewsStationNode(Node):
    """Publish one news message every 0.5 seconds."""

    def __init__(self):
        super().__init__('robot_news_station')
        self.robot_name_ = 'LIMO'
        self.publisher_ = self.create_publisher(String, 'robot_news', 10)
        self.timer_ = self.create_timer(0.5, self.publish_news)
        self.get_logger().info('Robot News Station has been started')

    def publish_news(self):
        msg = String()
        msg.data = 'Hi, this is ' + self.robot_name_ + \
            ' from the robot news station.'
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = RobotNewsStationNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
