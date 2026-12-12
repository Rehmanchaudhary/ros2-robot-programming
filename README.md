# ROS 2 Robot Programming - Labs 1 to 7

🌐 **Live site: https://rehmanchaudhary.github.io/ros2-robot-programming/**

My ROS 2 learning repository, following Dr Muhammad Kazim's
[ROS 2 Robot Programming course](https://kazimbalti.github.io/ros2-robot-programming-course/)
(University of Lahore).

> **Current progress (Dec 2026): Labs 1-7.**
> Nodes, topics, services, actions, custom interfaces, parameters,
> launch files, bags, and a turtlesim go-to-goal controller.
> The LIMO robot lectures (Part B) are not in this repo yet.

## Lab mapping

The course site describes Part A (Lectures 2-7) as: nodes, topics,
services, custom interfaces, parameters, launch files, bags and the
"Catch Them All" turtlesim project, with the go-to-goal controller in
Lecture 6. My lab folders follow that order:

| Lab | Topic | Main files | Doc |
| --- | --- | --- | --- |
| 1 | Nodes | `my_first_package` (`my_node`, `talker`, `listener`) | [docs/lab1-nodes.md](docs/lab1-nodes.md) |
| 2 | Topics | `robot_news_station`, `smartphone` | [docs/lab2-topics.md](docs/lab2-topics.md) |
| 3 | Services | `add_two_ints_server/client` | [docs/lab3-services.md](docs/lab3-services.md) |
| 4 | Actions | `fibonacci_action_server/client` | [docs/lab4-actions.md](docs/lab4-actions.md) |
| 5 | Custom interfaces + parameters | `my_robot_interfaces`, `parameters_node`, YAML config | [docs/lab5-custom-interfaces-parameters.md](docs/lab5-custom-interfaces-parameters.md) |
| 6 | Launch files + bags | `launch/*.launch.py`, `ros2 bag` | [docs/lab6-launch-files-bags.md](docs/lab6-launch-files-bags.md) |
| 7 | Turtlesim controller | `turtlesim_controller`, `turtle_math` | [docs/lab7-turtlesim-controller.md](docs/lab7-turtlesim-controller.md) |

Test evidence: [docs/test-results.md](docs/test-results.md).

Note: the exact lab numbering is my mapping of the Part A topics in
course order. If sir numbers a lab differently, the topic files and
docs above still show which work covers which topic.

## Setup

- Windows host with VMware Workstation
- Ubuntu 22.04 LTS virtual machine
- ROS 2 Humble Hawksbill
- Workspace: `~/ros2_ws` (source packages in `~/ros2_ws/src`)

## Build

```bash
source /opt/ros/humble/setup.bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

Expected output ends with `Summary: 3 packages finished`.
Run the two `source` lines again in every new terminal.

## Quick demos

```bash
# Lab 2: publisher + subscriber together
ros2 launch my_py_pkg robot_news.launch.py

# Lab 5: custom interfaces + parameters
ros2 launch my_py_pkg custom_interfaces.launch.py
ros2 launch my_py_pkg parameters.launch.py
ros2 param set /parameters_node led_brightness 99

# Lab 7: turtlesim go-to-goal controller
ros2 launch my_py_pkg turtlesim.launch.py
```

Each lab doc has the exact commands in order, the expected output,
and short viva questions with answers.

## Repository layout

```text
src/my_first_package/      Lab 1: first node, talker, listener (ament_python)
src/my_robot_interfaces/   Lab 5: RobotStatus.msg, SetLed.srv, CountUntil.action (ament_cmake)
src/my_py_pkg/             Labs 2-7 nodes, launch files, config YAML, tests (ament_python)
docs/                      Lab 1-7 notes and verified test results
```

## Licence

MIT - see [LICENSE](LICENSE).
