#!/usr/bin/env python3
"""Lab 1: my first ROS 2 node. It only prints one log message."""
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class MyNode(Node):
    """A very small node, to learn what a node is."""

    def __init__(self):
        super().__init__('my_node')
        self.get_logger().info(
            'Hello ROS 2! My first node has successfully started.')


def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
