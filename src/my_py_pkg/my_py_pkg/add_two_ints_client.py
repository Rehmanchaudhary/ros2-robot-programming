#!/usr/bin/env python3
"""Lab 3 service client: asks the server to add 7 and 8."""
import rclpy
from rclpy.executors import ExternalShutdownException
from example_interfaces.srv import AddTwoInts
from rclpy.node import Node


class AddTwoIntsClientNode(Node):
    """Call add_two_ints once, then stop."""

    def __init__(self):
        super().__init__('add_two_ints_client')
        self.client_ = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn('Waiting for add_two_ints service...')
        request = AddTwoInts.Request()
        request.a = 7
        request.b = 8
        self.future_ = self.client_.call_async(request)

    def callback_result(self, future):
        response = future.result()
        self.get_logger().info(f'7 + 8 = {response.sum}')


def main(args=None):
    rclpy.init(args=args)
    node = AddTwoIntsClientNode()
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
