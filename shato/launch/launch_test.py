from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, ExecuteProcess
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, TextSubstitution, Command
from ament_index_python.packages import get_package_share_directory, get_package_prefix
from launch_ros.actions import Node
from launch_ros.descriptions import ParameterValue
import os


def generate_launch_description():

    pkg_share = get_package_share_directory('shato')
    world_file = os.path.join(pkg_share, 'world', 'map.sdf')
    robot_file = os.path.join(pkg_share, 'robot/test_robot', 'robot.urdf.xacro')
    world_xacro = os.path.join(pkg_share, 'world', 'map.urdf.xacro')
    robot_sdf = Command(['xacro ', robot_file])

    world = DeclareLaunchArgument(
        'world',
        default_value=world_file,
    )
    robot= DeclareLaunchArgument(
        'robot',
        default_value=robot_sdf,
    )


    x_robot= DeclareLaunchArgument( 
        'x_pos',
        default_value='-7.425',
    )

    y_robot = DeclareLaunchArgument( 
        'y_pos',
        default_value='16.59', 
    )

    z_robot = DeclareLaunchArgument( 
        'z_pos',
        default_value='0.05',
    )

    yaw_robot = DeclareLaunchArgument(
        'yaw', 
        default_value='-1.5708', 
    )

    world_sdf = ExecuteProcess(
        cmd=['xacro', world_xacro, '-o', world_file],
        output='screen',
    )

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py')),
        launch_arguments={'gz_args': [LaunchConfiguration('world')]}.items(),
    )

    spawn_robot = Node(
        package='ros_gz_sim', executable='create',
        arguments=[
            '-name', 'miarobot',
            #'-file', LaunchConfiguration('robot'),
            '-string', robot_sdf,
            '-x', LaunchConfiguration('x_pos'),
            '-y', LaunchConfiguration('y_pos'),
            '-z', LaunchConfiguration('z_pos'),
            '-Y', LaunchConfiguration('yaw') 
        ],
        output='screen'
    )

    cmd_vel = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=[
            '/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist',
        ],
        output='screen',
    )


    keyboard = Node(
        package='movement_control',
        executable='keyboard',
        output='screen',
        arguments=[
            '--ros-args',
            '-r', 'cmd_vel:=/cmd_vel',
        ],
    )

    return LaunchDescription([
        world_sdf,
        world,
        robot,
        x_robot,
        y_robot,
        z_robot,
        yaw_robot,
        
        gazebo,
        spawn_robot,
        cmd_vel,
        keyboard,
    ])