from setuptools import find_packages, setup

package_name = 'my_first_package'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Abdul Rehman',
    maintainer_email='rehmanchaudhary1975@gmail.com',
    description='Lab 1 ROS 2 practice: first node, talker and listener.',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'my_executable = my_first_package.my_node:main',
            'my_node = my_first_package.my_node:main',
            'talker = my_first_package.talker:main',
            'listener = my_first_package.listener:main',
        ],
    },
)
