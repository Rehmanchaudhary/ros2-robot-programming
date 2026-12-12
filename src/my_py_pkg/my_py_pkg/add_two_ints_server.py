#!/usr/bin/env python3
"""Lab 3 service server: adds two integers."""
import rclpy
from rclpy.executors import ExternalShutdownException
from example_interfaces.srv import AddTwoInts
from rclpy.node import Node


class AddTwoIntsServerNode(Node):
    """Offer the add_two_ints service."""

    def __init__(self):
        super().__init__('add_two_ints_server')
        self.server_ = self.create_service(
            AddTwoInts, 'add_two_ints', self.callback_add_two_ints)
        self.get_logger().info('Add Two Ints server has been started')

    def callback_add_two_ints(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(
            f'{request.a} + {request.b} = {response.sum}')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = AddTwoIntsServerNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
