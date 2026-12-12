# Lab 8 - Robot Description (URDF/Xacro)

## Aim
Describe a differential-drive robot as links and joints in URDF,
generate that URDF from a Xacro file with properties and macros,
and display the model in RViz with live wheel joint states.

## Files
- `src/my_robot_description/urdf/robot.urdf.xacro` - model source
- `src/my_robot_description/urdf/robot.urdf` - generated URDF
- `src/my_robot_description/launch/display.launch.py`
- `src/my_robot_description/config/robot.rviz`
- `src/my_robot_description/my_robot_description/wheel_joint_state_publisher.py`
- `src/my_robot_description/package.xml` and `setup.py`

## The model
- `base_link` - root frame for the robot pose
- `chassis_link` - main body (box), fixed to `base_link`
- `left_wheel_link` / `right_wheel_link` - continuous joints, axis Y,
  both created from one Xacro wheel macro
- `caster_link` - front caster ball, fixed joint
- `lidar_link` and `camera_link` - sensors, fixed joints
- Every link has visual, collision and inertial geometry, and
  dimensions/masses are Xacro properties at the top of the file.

## Run
First, in every new terminal, run these two lines:

```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
```

Check the model without opening RViz:

**Terminal 1**
```bash
xacro ~/ros2_ws/src/my_robot_description/urdf/robot.urdf.xacro -o /tmp/robot.urdf
check_urdf /tmp/robot.urdf
```

Display the robot in RViz:

**Terminal 1**
```bash
ros2 launch my_robot_description display.launch.py
```

**Terminal 2** (while RViz is open)
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 topic list
ros2 run tf2_ros tf2_echo base_link left_wheel_link
```

## Expected output
`check_urdf` prints `Successfully Parsed XML` and the link tree:
`base_link` -> `chassis_link` -> camera, caster, both wheels and lidar.
The launch file opens RViz with the robot model on a grid, TF frames
shown, and the wheels slowly turning. `/robot_description`,
`/joint_states`, `/tf` and `/tf_static` appear in the topic list.

Test result (12 Dec 2026): Xacro generated the URDF, `check_urdf`
parsed it successfully with root link `base_link`, the display launch
started robot_state_publisher, the wheel joint state publisher and
RViz, and `tf2_echo base_link left_wheel_link` reported the wheel
transform with the wheel angle changing over time.

## How it works
1. Xacro properties hold the dimensions; macros build repeated parts
   (the two wheels, box inertials) from one definition.
2. The launch file processes the Xacro file into a URDF string and
   passes it to `robot_state_publisher` as `robot_description`.
3. `robot_state_publisher` publishes the model and the TF tree;
   the wheel node publishes `/joint_states` so the continuous
   wheel joints move.
4. RViz reads `/robot_description` and TF to draw the robot.
