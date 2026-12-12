# Lab 6 - Launch Files and Bags

## Aim
Start many nodes with one command, and record topic data in a bag.

## Files
- `src/my_py_pkg/launch/robot_news.launch.py`
- `src/my_py_pkg/launch/parameters.launch.py`
- `src/my_py_pkg/launch/custom_interfaces.launch.py`
- `src/my_py_pkg/launch/turtlesim.launch.py`
- `src/my_py_pkg/config/parameters.yaml`
- `src/my_py_pkg/config/turtlesim.yaml`

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

```bash
ros2 launch my_py_pkg robot_news.launch.py
ros2 launch my_py_pkg parameters.launch.py
```
Record a bag (publisher running in another terminal):
```bash
ros2 run my_py_pkg robot_news_station
ros2 bag record -o robot_news_bag /robot_news
ros2 bag info robot_news_bag
ros2 bag play robot_news_bag
```

## Expected output
One launch command starts publisher and subscriber together, and the
smartphone prints the LIMO news message. In my test the bag recorded
7 messages on `/robot_news` in about 3 seconds (25.0 KiB, sqlite3).

## Viva
- **Why use a launch file?** A real robot has many nodes. A launch file starts them all, with the right names and parameters, in one command.
- **What is a bag?** A recording of topic messages. I can play it back later to test my code without the real robot.
- **Where do launch and config files get installed?** `setup.py` copies them into `share/my_py_pkg/launch` and `share/my_py_pkg/config`.
