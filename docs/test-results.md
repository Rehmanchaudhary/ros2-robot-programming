# Test Results (verified on the VM, 2026-12-12)

Environment: Ubuntu 22.04.5 in VMware, ROS 2 Humble, workspace `~/ros2_ws`.
Build: `colcon build` - 4 packages finished
(`my_first_package`, `my_robot_interfaces`, `my_py_pkg`,
`my_robot_description`).
`turtlesim`, `example_interfaces`, `geometry_msgs`, `rosbag2`,
`robot_state_publisher` and `rviz2` were already installed;
`xacro` was installed for the user with pip (no sudo needed).

| Test | Result |
| --- | --- |
| Lab 1 `my_node` | Printed `Hello ROS 2! My first node has successfully started.` |
| Lab 2 `robot_news.launch.py` | Subscriber printed `Hi, this is LIMO from the robot news station.` repeatedly |
| Lab 3 service client | `7 + 8 = 15` |
| Lab 3 `ros2 service call` | `10 + 32 = 42`, response `sum=42` |
| Lab 4 Fibonacci action | Feedback up to `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]`, same final result |
| Lab 5 custom msg | `Received: LIMO battery=100.0% moving=True`, then 99.5, 99.0, ... |
| Lab 5 custom srv | `success=True, message='LED on=True brightness=200'` |
| Lab 5 custom action | Feedback 0 to 5, result `final_number: 5`, `SUCCEEDED` |
| Lab 5 parameters | YAML gave `led_brightness=200`, live set to `99` worked, `999` rejected with `led_brightness must be 0 to 255` |
| Lab 6 bag | Recorded 7 messages on `/robot_news`, 25.0 KiB, duration about 3 s |
| Lab 7 unit tests | `3 passed` (pytest `test_turtle_math.py`) |
| Lab 7 turtlesim on display | Spawned `(5.544445, 5.544445)`, reached goal 1 `(8.0, 8.0)`, then pose about `(2.22, 2.37)` heading to goal 2 `(2.0, 2.0)` |
| Lab 3/4 clients exit | Service client printed `7 + 8 = 15` and exited (code 0); Fibonacci client printed feedback to 55, result, and exited (code 0) |
| Lab 5 publish_period | Live set to `0.5` halved the log interval (1.0 s to 0.5 s); `-1.0` rejected |
| Lab 8 Xacro + check_urdf | Xacro generated `robot.urdf`; `check_urdf` printed `Successfully Parsed XML`, root `base_link` with chassis, camera, caster, both wheels, lidar |
| Lab 8 display launch | robot_state_publisher, wheel joint state publisher and RViz started; `/robot_description`, `/joint_states`, `/tf` present; `tf2_echo base_link left_wheel_link` showed the wheel transform changing |

Note: nodes that run forever were stopped with a timeout during tests,
so the test log shows them being stopped on purpose. That is expected.
