# Lab 5 - Custom Interfaces and Parameters

## Aim
Make my own message, service and action types, and use parameters
with a YAML file and live updates.

## Files
- `src/my_robot_interfaces/msg/RobotStatus.msg`
- `src/my_robot_interfaces/srv/SetLed.srv`
- `src/my_robot_interfaces/action/CountUntil.action`
- `src/my_robot_interfaces/CMakeLists.txt` and `package.xml`
- `src/my_py_pkg/my_py_pkg/robot_status_publisher.py`
- `src/my_py_pkg/my_py_pkg/robot_status_subscriber.py`
- `src/my_py_pkg/my_py_pkg/set_led_server.py` and `set_led_client.py`
- `src/my_py_pkg/my_py_pkg/count_until_action_server.py` and `count_until_action_client.py`
- `src/my_py_pkg/my_py_pkg/parameters_node.py`
- `src/my_py_pkg/config/parameters.yaml`

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

**Terminal 1** — interface definitions, then the custom interfaces demo:
```bash
ros2 interface show my_robot_interfaces/msg/RobotStatus
ros2 interface show my_robot_interfaces/srv/SetLed
ros2 interface show my_robot_interfaces/action/CountUntil
ros2 launch my_py_pkg custom_interfaces.launch.py
```

**Terminal 2** — call the service and action while Terminal 1 runs:
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 service call /set_led my_robot_interfaces/srv/SetLed "{led_on: true, brightness: 200}"
ros2 action send_goal /count_until my_robot_interfaces/action/CountUntil "{target_number: 5}" --feedback
```

Parameters demo — **Terminal 1**:
```bash
ros2 launch my_py_pkg parameters.launch.py
```

**Terminal 2**:
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 param get /parameters_node led_brightness
ros2 param set /parameters_node led_brightness 99
ros2 param set /parameters_node led_brightness 999
ros2 param set /parameters_node publish_period 0.5
```

## Expected output
- Robot status: `Received: LIMO battery=100.0% moving=True`, battery slowly falls.
- Set LED response: `success=True, message='LED on=True brightness=200'`.
- Count action feedback `0, 1, 2, 3, 4, 5`, result `final_number: 5`, status `SUCCEEDED`.
- Parameter starts at `200` from YAML, changes live to `99`, and `999` is rejected because brightness must be 0 to 255. Setting `publish_period` to `0.5` makes the log print twice as fast.
