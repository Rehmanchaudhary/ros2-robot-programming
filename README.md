# ROS 2 Robot Programming

My ROS 2 learning repository, following Dr Muhammad Kazim's
[ROS 2 Robot Programming course](https://kazimbalti.github.io/ros2-robot-programming-course/).

> **Current progress (Dec 2026): Mission Zero + Lecture One.**
> This repo contains my first ROS 2 package (talker/listener) and turtlesim
> practice notes. It does not yet cover the later lectures or the LIMO robot work.

## Setup

- Windows host with VMware Workstation Pro
- Ubuntu 22.04 LTS virtual machine
- ROS 2 Humble Hawksbill
- Workspace: `~/ros2_ws` (source packages in `~/ros2_ws/src`)

## What ROS 2 is

ROS 2 (Robot Operating System 2) is a framework for building robot software
as independent programs called **nodes** that communicate by publishing and
subscribing to **topics** (and using services/actions for request/response and
long-running goals). A camera, a motor driver, and a navigation algorithm can
each be a node that talks to the others.

## Build the workspace

```bash
cd ~/ros2_ws
colcon build
source install/setup.bash
```

- `colcon build` compiles every package in `src/`.
- `source install/setup.bash` makes the built packages available in this
  terminal. Add it to `~/.bashrc` to run it automatically in new terminals.

Expected output: colcon reports the package finishing, e.g.
`Finished <<< my_first_package`.

## Talker / listener (Lecture One practice)

Package: `src/my_first_package` — a standard `ament_python` package.

Run the talker in one terminal:

```bash
ros2 run my_first_package talker
```

Expected output: it publishes a `Hello World` counter message on the
`/chatter` topic about twice per second.

Watch the topic in a second terminal (source the workspace first):

```bash
ros2 topic echo /chatter
```

Expected output: a stream of messages such as `data: Hello World: 159`,
`data: Hello World: 160`, and so on.

Run the listener instead to receive the messages in code:

```bash
ros2 run my_first_package listener
```

Expected output: `I heard: "Hello World: <counter>"` for each message.

## Turtlesim basics

Start the simulator in one terminal:

```bash
ros2 run turtlesim turtlesim_node
```

Expected output: a window opens showing a turtle in the centre.

Drive it with the keyboard in a second terminal:

```bash
ros2 run turtlesim turtle_teleop_key
```

Expected output: arrow keys move the turtle and it leaves a line behind it.
Each terminal is a separate node; they communicate over topics.

## Repository layout

```text
src/my_first_package/
  package.xml                 package metadata and dependencies
  setup.py                    ament_python build/entry-point definition
  resource/my_first_package   ament resource marker
  my_first_package/
    talker.py                 publishes Hello World on /chatter
    listener.py               subscribes to /chatter and logs messages
```

## Licence

MIT — see [LICENSE](LICENSE).
