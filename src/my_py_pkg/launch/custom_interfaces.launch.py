"""Lab 5/6 launch file: custom message publisher and subscriber."""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='my_py_pkg', executable='robot_status_publisher',
             name='robot_status_publisher', output='screen'),
        Node(package='my_py_pkg', executable='robot_status_subscriber',
             name='robot_status_subscriber', output='screen'),
        Node(package='my_py_pkg', executable='set_led_server',
             name='set_led_server', output='screen'),
        Node(package='my_py_pkg', executable='count_until_action_server',
             name='count_until_action_server', output='screen'),
    ])
