#!/usr/bin/env python3
"""Lab 5: custom CountUntil action server with feedback/cancel."""
import time

import rclpy
from my_robot_interfaces.action import CountUntil
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node


class CountUntilActionServerNode(Node):
    """Count from 0 to the target, one number every 0.5 seconds."""

    def __init__(self):
        super().__init__('count_until_action_server')
        self.server_ = ActionServer(
            self, CountUntil, 'count_until',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback,
            callback_group=ReentrantCallbackGroup())
        self.get_logger().info('Count Until action server has been started')

    def goal_callback(self, goal_request):
        if goal_request.target_number <= 0:
            return GoalResponse.REJECT
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().info('Received cancel request')
        return CancelResponse.ACCEPT

    def execute_callback(self, goal_handle):
        target = goal_handle.request.target_number
        feedback = CountUntil.Feedback()
        for current in range(target + 1):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                result = CountUntil.Result()
                result.final_number = current
                self.get_logger().info(f'Goal canceled at {current}')
                return result
            feedback.current_number = current
            goal_handle.publish_feedback(feedback)
            self.get_logger().info(f'Counting: {current}')
            time.sleep(0.5)
        goal_handle.succeed()
        result = CountUntil.Result()
        result.final_number = target
        self.get_logger().info(f'Finished counting to {target}')
        return result


def main(args=None):
    rclpy.init(args=args)
    node = CountUntilActionServerNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    executor.spin()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
