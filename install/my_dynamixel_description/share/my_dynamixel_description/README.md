# my_dynamixel_description

Minimal `ros2_control` description package for running one Dynamixel motor with
`dynamixel_hardware_interface`.

## Build

```bash
cd /home/siel/dynamixel_ros2_control
source /opt/ros/humble/setup.bash
colcon build --packages-select my_dynamixel_description
source install/setup.bash
```

## Launch

By default this launch file uses fake hardware, so you can verify the ROS graph
without a connected Dynamixel.

```bash
ros2 launch my_dynamixel_description bringup.launch.py
```

Use the real Dynamixel hardware interface when your motor is connected:

```bash
ros2 launch my_dynamixel_description bringup.launch.py use_fake_hardware:=false port_name:=/dev/ttyUSB0 baud_rate:=57600 dxl_id:=1
```

The velocity command topic is:

```bash
/velocity_controller/commands
```

Example command:

```bash
ros2 topic pub --once /velocity_controller/commands std_msgs/msg/Float64MultiArray "{data: [0.5]}"
```

If launch output looks like it is using old settings, stop any previous ROS nodes
or use a fresh `ROS_DOMAIN_ID`.
