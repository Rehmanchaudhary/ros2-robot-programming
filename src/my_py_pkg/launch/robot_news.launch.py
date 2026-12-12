"""Lab 2/6 launch file: start publisher and subscriber together."""
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='my_py_pkg', executable='robot_news_station',
             name='robot_news_station', output='screen'),
        Node(package='my_py_pkg', executable='smartphone',
             name='smartphone', output='screen'),
    ])
