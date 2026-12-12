"""Lab 6/7 launch file: turtlesim plus go-to-goal controller."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('my_py_pkg'),
        'config', 'turtlesim.yaml')
    return LaunchDescription([
        Node(package='turtlesim', executable='turtlesim_node',
             name='turtlesim', output='screen'),
        Node(package='my_py_pkg', executable='turtlesim_controller',
             name='turtlesim_controller', output='screen',
             parameters=[config]),
    ])
