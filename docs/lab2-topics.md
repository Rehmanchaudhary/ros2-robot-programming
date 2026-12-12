# Lab 2 - Topics (publisher and subscriber)

## Aim
Send messages from one node to another on a topic.

## Files
- `src/my_py_pkg/my_py_pkg/robot_news_station.py` - publisher
- `src/my_py_pkg/my_py_pkg/smartphone.py` - subscriber

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

Terminal 1:
```bash
ros2 run my_py_pkg robot_news_station
```
Terminal 2:
```bash
ros2 run my_py_pkg smartphone
```
Or watch the topic directly:
```bash
ros2 topic echo /robot_news
ros2 topic hz /robot_news
```

## Expected output
The smartphone prints `Hi, this is LIMO from the robot news station.` about twice per second.

## Viva
- **What is a topic?** A named channel where nodes publish and subscribe to messages.
- **Publisher vs subscriber?** A publisher sends messages; a subscriber receives them with a callback function.
- **What is the `10` in `create_publisher(..., 10)`?** The queue size: how many messages to keep if the receiver is slow.
