"""Lab 5/6 launch file: parameters node with its YAML config."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config = os.path.join(
        get_package_share_directory('my_py_pkg'),
        'config', 'parameters.yaml')
    return LaunchDescription([
        Node(package='my_py_pkg', executable='parameters_node',
             name='parameters_node', output='screen',
             parameters=[config]),
    ])
