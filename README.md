# ROS 2 Robot Programming - Labs 1 to 8

[![ROS 2 Build](https://github.com/Rehmanchaudhary/ros2-robot-programming/actions/workflows/ros2-build.yml/badge.svg)](https://github.com/Rehmanchaudhary/ros2-robot-programming/actions/workflows/ros2-build.yml)

🌐 **Live site: https://rehmanchaudhary.github.io/ros2-robot-programming/**

▶️ **[Interactive live demo](https://rehmanchaudhary.github.io/ros2-robot-programming/#demo)** — the Lab 7 turtlesim go-to-goal controller, Lab 8 robot and Lab 2 topic flow, animated in the browser. No ROS install needed; click the field to set the turtle a new goal.

A ROS 2 project covering the core building blocks of robot software:
nodes, topics, services, actions, custom interfaces, parameters,
launch files, bags, a turtlesim go-to-goal controller, and a
URDF/Xacro robot description.
Built and tested on Ubuntu 22.04 with ROS 2 Humble.

## Labs

The labs cover, in order: nodes, topics, services, actions, custom
interfaces, parameters, launch files, bags, a turtlesim
go-to-goal controller, and robot description with URDF/Xacro.

| Lab | Topic | Main files | Doc |
| --- | --- | --- | --- |
| 1 | Nodes | `my_first_package` (`my_node`, `talker`, `listener`) | [docs/lab1-nodes.md](docs/lab1-nodes.md) |
| 2 | Topics | `robot_news_station`, `smartphone` | [docs/lab2-topics.md](docs/lab2-topics.md) |
| 3 | Services | `add_two_ints_server/client` | [docs/lab3-services.md](docs/lab3-services.md) |
| 4 | Actions | `fibonacci_action_server/client` | [docs/lab4-actions.md](docs/lab4-actions.md) |
| 5 | Custom interfaces + parameters | `my_robot_interfaces`, `parameters_node`, YAML config | [docs/lab5-custom-interfaces-parameters.md](docs/lab5-custom-interfaces-parameters.md) |
| 6 | Launch files + bags | `launch/*.launch.py`, `ros2 bag` | [docs/lab6-launch-files-bags.md](docs/lab6-launch-files-bags.md) |
| 7 | Turtlesim controller | `turtlesim_controller`, `turtle_math` | [docs/lab7-turtlesim-controller.md](docs/lab7-turtlesim-controller.md) |
| 8 | Robot description (URDF/Xacro) | `my_robot_description`, `robot.urdf.xacro`, RViz launch | [docs/lab8-robot-description.md](docs/lab8-robot-description.md) |

Test results: [docs/test-results.md](docs/test-results.md).

## Setup

- Ubuntu 22.04 LTS (a VMware virtual machine in my setup)
- ROS 2 Humble Hawksbill
- This repository root is the colcon workspace root (`src/` is at the top)

## Build

```bash
git clone https://github.com/Rehmanchaudhary/ros2-robot-programming.git
cd ros2-robot-programming
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build
source install/setup.bash
```

Expected output ends with `Summary: 4 packages finished`.
Run the two `source` lines again in every new terminal.

## Quick demos

Lab 2 — publisher + subscriber together:

**Terminal 1**
```bash
ros2 launch my_py_pkg robot_news.launch.py
```

Lab 5 — parameters:

**Terminal 1**
```bash
ros2 launch my_py_pkg parameters.launch.py
```

**Terminal 2**
```bash
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 param set /parameters_node led_brightness 99
ros2 param set /parameters_node publish_period 0.5
```

Lab 7 — turtlesim go-to-goal controller:

**Terminal 1**
```bash
ros2 launch my_py_pkg turtlesim.launch.py
```

Lab 8 — robot description in RViz:

**Terminal 1**
```bash
ros2 launch my_robot_description display.launch.py
```

Each lab document lists the aim, files, run commands in order and the
expected output.

## Repository layout

```text
src/my_first_package/      Lab 1: first node, talker, listener (ament_python)
src/my_robot_interfaces/   Lab 5: RobotStatus.msg, SetLed.srv, CountUntil.action (ament_cmake)
src/my_py_pkg/             Labs 2-7 nodes, launch files, config YAML, tests (ament_python)
src/my_robot_description/  Lab 8: URDF/Xacro robot model, RViz launch (ament_python)
docs/                      Lab 1-8 notes and test results
index.html                 Project web page (GitHub Pages)
```

## Licence

MIT - see [LICENSE](LICENSE).
