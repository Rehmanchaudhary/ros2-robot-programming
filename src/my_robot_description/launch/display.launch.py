"""Lab 8 launch file: robot model in RViz (URDF/Xacro)."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def robot_description():
    """Process the Xacro file; fall back to the generated URDF."""
    urdf_dir = os.path.join(
        get_package_share_directory('my_robot_description'), 'urdf')
    xacro_file = os.path.join(urdf_dir, 'robot.urdf.xacro')
    try:
        import xacro
        return xacro.process_file(xacro_file).toxml()
    except ImportError:
        with open(os.path.join(urdf_dir, 'robot.urdf')) as f:
            return f.read()


def generate_launch_description():
    rviz_config = os.path.join(
        get_package_share_directory('my_robot_description'),
        'config', 'robot.rviz')
    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'robot_description': robot_description()}],
        ),
        Node(
            package='my_robot_description',
            executable='wheel_joint_state_publisher',
            name='wheel_joint_state_publisher',
            output='screen',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', rviz_config],
        ),
    ])
