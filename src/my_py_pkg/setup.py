import os
from glob import glob

from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'),
            glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Abdul Rehman',
    maintainer_email='rehmanchaudhary1975@gmail.com',
    description='Labs 2-7 ROS 2 practice package.',
    license='MIT',
    extras_require={'test': ['pytest']},
    entry_points={
        'console_scripts': [
            'robot_news_station = my_py_pkg.robot_news_station:main',
            'smartphone = my_py_pkg.smartphone:main',
            'add_two_ints_server = my_py_pkg.add_two_ints_server:main',
            'add_two_ints_client = my_py_pkg.add_two_ints_client:main',
            'fibonacci_action_server = '
            'my_py_pkg.fibonacci_action_server:main',
            'fibonacci_action_client = '
            'my_py_pkg.fibonacci_action_client:main',
            'robot_status_publisher = '
            'my_py_pkg.robot_status_publisher:main',
            'robot_status_subscriber = '
            'my_py_pkg.robot_status_subscriber:main',
            'set_led_server = my_py_pkg.set_led_server:main',
            'set_led_client = my_py_pkg.set_led_client:main',
            'count_until_action_server = '
            'my_py_pkg.count_until_action_server:main',
            'count_until_action_client = '
            'my_py_pkg.count_until_action_client:main',
            'parameters_node = my_py_pkg.parameters_node:main',
            'turtlesim_controller = my_py_pkg.turtlesim_controller:main',
        ],
    },
)
