# Lab 1 - Nodes

## Aim
Learn what a ROS 2 node is and run my first node.

## Files
- `src/my_first_package/my_first_package/my_node.py`
- `src/my_first_package/my_first_package/talker.py`
- `src/my_first_package/my_first_package/listener.py`

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

```bash
ros2 run my_first_package my_node
```

## Expected output
`[my_node]: Hello ROS 2! My first node has successfully started.`
Press Ctrl+C to stop.
