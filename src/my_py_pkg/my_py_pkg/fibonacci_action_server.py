#!/usr/bin/env python3
"""Lab 4 action server: Fibonacci with feedback and cancel."""
import time

import rclpy
from example_interfaces.action import Fibonacci
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node


class FibonacciActionServerNode(Node):
    """Compute a Fibonacci sequence step by step."""

    def __init__(self):
        super().__init__('fibonacci_action_server')
        self.server_ = ActionServer(
            self, Fibonacci, 'fibonacci',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback,
            callback_group=ReentrantCallbackGroup())
        self.get_logger().info('Fibonacci action server has been started')

    def goal_callback(self, goal_request):
        self.get_logger().info(
            f'Received goal: order={goal_request.order}')
        if goal_request.order <= 0:
            return GoalResponse.REJECT
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Received cancel request')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        order = goal_handle.request.order
        sequence = [0, 1]
        feedback = Fibonacci.Feedback()
        for i in range(1, order):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                result = Fibonacci.Result()
                result.sequence = sequence
                self.get_logger().info('Goal canceled')
                return result
            sequence.append(sequence[i] + sequence[i - 1])
            feedback.sequence = sequence
            goal_handle.publish_feedback(feedback)
            self.get_logger().info(f'Feedback: {sequence}')
            time.sleep(0.5)
        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = sequence
        self.get_logger().info(f'Result: {sequence}')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = FibonacciActionServerNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    executor.spin()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
