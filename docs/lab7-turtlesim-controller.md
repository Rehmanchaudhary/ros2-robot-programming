# Lab 7 - Turtlesim Go-To-Goal Controller (Catch Them All style)

## Aim
Drive the turtlesim turtle to a list of goals automatically:
reach one target, then move to the next target.

## Files
- `src/my_py_pkg/my_py_pkg/turtlesim_controller.py`
- `src/my_py_pkg/my_py_pkg/turtle_math.py` - pure maths, unit tested
- `src/my_py_pkg/test/test_turtle_math.py`
- `src/my_py_pkg/launch/turtlesim.launch.py`
- `src/my_py_pkg/config/turtlesim.yaml`

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

```bash
ros2 launch my_py_pkg turtlesim.launch.py
```
In a second terminal:
```bash
ros2 topic echo /turtle1/pose
ros2 topic echo /turtle1/cmd_vel
```

## Expected output
A turtlesim window opens. The turtle starts at about `(5.54, 5.54)`,
drives to `(8.0, 8.0)`, then to `(2.0, 2.0)`, `(8.0, 2.0)` and
`(5.5, 5.5)`. The controller logs `Reached goal 1: (8.0, 8.0)` and so on.

Verified on my VM on 2026-12-12: turtle spawned at `(5.544445, 5.544445)`,
reached goal 1 `(8.0, 8.0)`, then was seen at about `(2.22, 2.37)`
on its way to goal 2. The maths unit tests also pass: 3 passed.

## How it works
1. Subscribe to `/turtle1/pose` to know where the turtle is.
2. Compute distance and angle error to the target (`turtle_math.py`).
3. Publish a `Twist` on `/turtle1/cmd_vel`: linear speed from distance,
   angular speed from angle error. This is a simple P controller.
4. If distance is below `0.1`, stop, log the goal, and take the next goal.

## Viva
- **What is `cmd_vel`?** The velocity command topic. `linear.x` is forward speed and `angular.z` is turning speed.
- **Why `atan2`?** It gives the direction angle from the turtle to the target.
- **Why normalize the angle?** So the turtle always turns the short way, between -pi and pi.
- **What is a P controller?** Output is proportional to error: far from the goal means faster, close means slower.
