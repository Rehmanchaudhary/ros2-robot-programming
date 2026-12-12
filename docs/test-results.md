# Test Results (verified on the VM, 2026-12-12)

Environment: Ubuntu 22.04.5 in VMware, ROS 2 Humble, workspace `~/ros2_ws`.
Build: `colcon build` - 3 packages finished
(`my_first_package`, `my_robot_interfaces`, `my_py_pkg`).
All needed packages were already installed (`turtlesim`,
`example_interfaces`, `geometry_msgs`, `rosbag2`); nothing had to be
installed with apt.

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

Note: nodes that run forever were stopped with a timeout during tests,
so the test log shows them being stopped on purpose. That is expected.
