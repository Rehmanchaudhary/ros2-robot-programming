#!/usr/bin/env python3
"""Lab 7: drive the turtlesim turtle to a list of goals.

This is a simple go-to-goal controller in the style of the
Catch Them All project: reach one target, then move to the next.
"""
import rclpy
from rclpy.executors import ExternalShutdownException
from geometry_msgs.msg import Twist
from my_py_pkg.turtle_math import compute_velocity
from rclpy.node import Node
from turtlesim.msg import Pose


class TurtlesimControllerNode(Node):
    """Subscribe to turtle pose, publish velocity commands."""

    def __init__(self):
        super().__init__('turtlesim_controller')
        self.declare_parameter('target_x', 8.0)
        self.declare_parameter('target_y', 8.0)
        self.declare_parameter('linear_gain', 0.5)
        self.declare_parameter('angular_gain', 4.0)
        target_x = self.get_parameter('target_x').value
        target_y = self.get_parameter('target_y').value
        # First goal comes from parameters, then these extra goals.
        self.goals_ = [(target_x, target_y), (2.0, 2.0), (8.0, 2.0),
                       (5.5, 5.5)]
        self.goal_index_ = 0
        self.pose_ = None
        self.publisher_ = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10)
        self.subscriber_ = self.create_subscription(
            Pose, '/turtle1/pose', self.callback_pose, 10)
        self.timer_ = self.create_timer(0.1, self.control_loop)
        self.get_logger().info(
            f'Turtlesim controller started, first goal {self.goals_[0]}')

    def callback_pose(self, msg):
        self.pose_ = msg

    def control_loop(self):
        if self.pose_ is None or self.goal_index_ >= len(self.goals_):
            return
        target_x, target_y = self.goals_[self.goal_index_]
        linear_x, angular_z, distance = compute_velocity(
            self.pose_.x, self.pose_.y, self.pose_.theta,
            target_x, target_y,
            self.get_parameter('linear_gain').value,
            self.get_parameter('angular_gain').value)
        msg = Twist()
        if distance < 0.1:
            self.get_logger().info(
                f'Reached goal {self.goal_index_ + 1}: '
                f'({target_x}, {target_y})')
            self.goal_index_ += 1
            if self.goal_index_ >= len(self.goals_):
                self.get_logger().info('All goals reached. Stopping.')
            else:
                self.get_logger().info(
                    f'Next goal: {self.goals_[self.goal_index_]}')
            msg.linear.x = 0.0
            msg.angular.z = 0.0
        else:
            msg.linear.x = linear_x
            msg.angular.z = angular_z
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = TurtlesimControllerNode()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
