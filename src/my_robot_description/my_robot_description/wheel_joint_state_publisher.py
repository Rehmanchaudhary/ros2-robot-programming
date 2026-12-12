#!/usr/bin/env python3
"""Lab 8: publish wheel joint states so the URDF model can move in RViz."""
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import JointState


class WheelJointStatePublisher(Node):
    """Publish slowly turning left/right wheel positions on /joint_states."""

    def __init__(self):
        super().__init__('wheel_joint_state_publisher')
        self.publisher_ = self.create_publisher(JointState, 'joint_states', 10)
        self.angle_ = 0.0
        self.timer_ = self.create_timer(0.05, self.timer_callback)
        self.get_logger().info('Wheel joint state publisher started')

    def timer_callback(self):
        self.angle_ = (self.angle_ + 0.05) % (2.0 * math.pi)
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['left_wheel_joint', 'right_wheel_joint']
        msg.position = [self.angle_, self.angle_]
        msg.velocity = [1.0, 1.0]
        self.publisher_.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = WheelJointStatePublisher()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    node.destroy_node()
    if rclpy.ok():
        rclpy.shutdown()


if __name__ == '__main__':
    main()
