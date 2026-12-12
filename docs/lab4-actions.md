# Lab 4 - Actions

## Aim
Use an action for a long task with feedback: Fibonacci numbers.

## Files
- `src/my_py_pkg/my_py_pkg/fibonacci_action_server.py`
- `src/my_py_pkg/my_py_pkg/fibonacci_action_client.py`

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

Terminal 1:
```bash
ros2 run my_py_pkg fibonacci_action_server
```
Terminal 2:
```bash
ros2 run my_py_pkg fibonacci_action_client
ros2 action list
ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci "{order: 10}" --feedback
```

## Expected output
Feedback grows step by step: `[0, 1, 1]`, `[0, 1, 1, 2]`, and so on.
Final result: `[0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]`.

## Viva
- **Service vs action?** An action is for long tasks. It gives feedback while working and can be cancelled.
- **What are goal, feedback and result?** Goal is the request, feedback is progress, result is the final answer.
- **Why a MultiThreadedExecutor here?** So the server can receive a cancel request while it is still working on the goal.
