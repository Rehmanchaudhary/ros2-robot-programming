#!/usr/bin/env python3
"""Lab 5: custom CountUntil action client, target 5."""
import rclpy
from rclpy.executors import ExternalShutdownException
from my_robot_interfaces.action import CountUntil
from rclpy.action import ActionClient
from rclpy.node import Node


class CountUntilActionClientNode(Node):
    """Send one goal and print feedback and result."""

    def __init__(self):
        super().__init__('count_until_action_client')
        self.done_ = False
        self.client_ = ActionClient(self, CountUntil, 'count_until')
        self.client_.wait_for_server()
        goal = CountUntil.Goal()
        goal.target_number = 5
        future = self.client_.send_goal_async(
            goal, feedback_callback=self.feedback_callback)
        future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected')
            self.done_ = True
            return
        self.get_logger().info('Goal accepted')
        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def feedback_callback(self, feedback_msg):
        self.get_logger().info(
            f'Feedback: {feedback_msg.feedback.current_number}')

    def result_callback(self, future):
        result = future.result().result
        self.get_logger().info(f'Result: final_number={result.final_number}')
        self.done_ = True


def main(args=None):
    rclpy.init(args=args)
    node = CountUntilActionClientNode()
    try:
        while rclpy.ok() and not node.done_:
            rclpy.spin_once(node, timeout_sec=0.1)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
