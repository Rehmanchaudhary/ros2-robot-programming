# Lab 3 - Services

## Aim
Use a service for a quick request and response: add two integers.

## Files
- `src/my_py_pkg/my_py_pkg/add_two_ints_server.py`
- `src/my_py_pkg/my_py_pkg/add_two_ints_client.py`

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

Terminal 1:
```bash
ros2 run my_py_pkg add_two_ints_server
```
Terminal 2:
```bash
ros2 run my_py_pkg add_two_ints_client
ros2 service list
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 10, b: 32}"
```

## Expected output
Client: `7 + 8 = 15`. Service call response: `sum=42`.

## Viva
- **Topic vs service?** A topic is a continuous stream with no reply. A service is one request and one response.
- **When should I use a service?** For a short task that finishes quickly, like adding numbers or switching an LED.
- **What if the server is not running?** The client waits, which is why the client calls `wait_for_service()`.
