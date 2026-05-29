from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, RegisterEventHandler, TimerAction
from launch.event_handlers import OnProcessExit
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    port_name = LaunchConfiguration("port_name")
    baud_rate = LaunchConfiguration("baud_rate")
    dxl_id = LaunchConfiguration("dxl_id")
    operating_mode = LaunchConfiguration("operating_mode")
    disable_torque_at_init = LaunchConfiguration("disable_torque_at_init")
    use_fake_hardware = LaunchConfiguration("use_fake_hardware")

    robot_description_file = PathJoinSubstitution(
        [FindPackageShare("my_dynamixel_description"), "urdf", "my_dynamixel.urdf.xacro"]
    )
    controllers_file = PathJoinSubstitution(
        [FindPackageShare("my_dynamixel_description"), "config", "controllers.yaml"]
    )

    robot_description = {
        "robot_description": Command(
            [
                FindExecutable(name="xacro"),
                " ",
                robot_description_file,
                " port_name:=",
                port_name,
                " baud_rate:=",
                baud_rate,
                " dxl_id:=",
                dxl_id,
                " operating_mode:=",
                operating_mode,
                " disable_torque_at_init:=",
                disable_torque_at_init,
                " use_fake_hardware:=",
                use_fake_hardware,
            ]
        )
    }

    control_node = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[controllers_file],
        remappings=[("~/robot_description", "/robot_description")],
        output="screen",
    )

    robot_state_publisher_node = Node(
        package="robot_state_publisher",
        executable="robot_state_publisher",
        parameters=[robot_description],
        output="screen",
    )

    joint_state_broadcaster_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["joint_state_broadcaster", "--controller-manager", "/controller_manager"],
        output="screen",
    )

    velocity_controller_spawner = Node(
        package="controller_manager",
        executable="spawner",
        arguments=["velocity_controller", "--controller-manager", "/controller_manager"],
        output="screen",
    )

    delayed_joint_state_broadcaster_spawner = TimerAction(
        period=2.0,
        actions=[joint_state_broadcaster_spawner],
    )

    delayed_velocity_controller_spawner = RegisterEventHandler(
        OnProcessExit(
            target_action=joint_state_broadcaster_spawner,
            on_exit=[velocity_controller_spawner],
        )
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "port_name",
                default_value="/dev/ttyUSB0",
                description="Serial port connected to the Dynamixel bus.",
            ),
            DeclareLaunchArgument(
                "baud_rate",
                default_value="57600",
                description="Dynamixel baud rate.",
            ),
            DeclareLaunchArgument(
                "dxl_id",
                default_value="1",
                description="Dynamixel ID.",
            ),
            DeclareLaunchArgument(
                "operating_mode",
                default_value="1",
                description="Dynamixel operating mode. 1 is velocity control mode.",
            ),
            DeclareLaunchArgument(
                "disable_torque_at_init",
                default_value="true",
                description="Disable torque during initialization if it is already enabled.",
            ),
            DeclareLaunchArgument(
                "use_fake_hardware",
                default_value="true",
                description="Use ros2_control fake hardware instead of a real Dynamixel.",
            ),
            control_node,
            robot_state_publisher_node,
            delayed_joint_state_broadcaster_spawner,
            delayed_velocity_controller_spawner,
        ]
    )
