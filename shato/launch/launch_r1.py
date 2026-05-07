from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, ExecuteProcess
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, Command
from ament_index_python.packages import get_package_share_directory
from launch_ros.actions import Node
from launch_ros.descriptions import ParameterValue
import os

def generate_launch_description():

    pkg_share = get_package_share_directory('shato')
    world_xacro = os.path.join(pkg_share, 'world', 'map.urdf.xacro')
    world_file = os.path.join(pkg_share, 'world', 'map.sdf')
    robot_file = os.path.join(pkg_share, 'robot/r1', 'robot.urdf.xacro')
    rviz_config = os.path.join(pkg_share, 'rviz', 'shato.rviz')

    robot_description = Command(['xacro ', robot_file])

    world_sdf = ExecuteProcess(
        cmd=['xacro', world_xacro, '-o', world_file],
        output='screen'
    )
    
    world = DeclareLaunchArgument(
        'world',
        default_value=world_file,
    )

    x_robot = DeclareLaunchArgument(
        'x_pos',
        default_value='-7.425',
    )

    y_robot = DeclareLaunchArgument( 
        'y_pos',
        default_value='16.59', 
    )

    z_robot = DeclareLaunchArgument( 
        'z_pos',
        default_value='0.5',
    )

    yaw_robot = DeclareLaunchArgument(
        'yaw', 
        default_value='-1.5708', 
    )



    # Gazebo
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py')),
        launch_arguments={'gz_args': [LaunchConfiguration('world')]}.items(),
    )

    # Spawn robot
    spawn_robot = Node(
        package='ros_gz_sim', executable='create',
        arguments=[
            '-name', 'r1_robot',
            '-string', robot_description,
            '-x', LaunchConfiguration('x_pos'),
            '-y', LaunchConfiguration('y_pos'),
            '-z', LaunchConfiguration('z_pos'),
            '-Y', LaunchConfiguration('yaw') 
        ],
        output='screen'
    )

    # Bridges
    cmd_vel_bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=['/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist'],
        output='screen',
    )

    lidar_bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=['/scan@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan'],
        output='screen',
    )

    imu_bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=['/bno055/imu_raw@sensor_msgs/msg/Imu@gz.msgs.IMU'],
        output='screen',
    )

    # Joint states bridge for RViz wheel visualization
    joint_states_bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=['/joint_states@sensor_msgs/msg/JointState[gz.msgs.Model'],
        output='screen',
    )

    # RGBD Camera bridge
    camera_bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=[
            '/camera/image@sensor_msgs/msg/Image[gz.msgs.Image',
            '/camera/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo',
            '/camera/depth_image@sensor_msgs/msg/Image[gz.msgs.Image',
            '/camera/points@sensor_msgs/msg/PointCloud2[gz.msgs.PointCloudPacked'
        ],
        output='screen',
    )

    # IMU converter
    imu_converter = Node(
        package='shato',
        executable='imu_converter',
        output='screen',
    )

    # Keyboard control
    keyboard = Node(
        package='movement_control',
        executable='keyboard_gazebo',
        output='screen',
        arguments=['--ros-args', '-r', 'cmd_vel:=/cmd_vel'],
    )

    # TF - Robot State Publisher
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': ParameterValue(robot_description, value_type=str)}],
        output='screen',
    )

    # RViz
    rviz = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_config],
        output='screen',
    )

    return LaunchDescription([
        world_sdf,
        world,
        x_robot,
        y_robot,
        z_robot,
        yaw_robot,
        
        gazebo,
        spawn_robot,
        
        cmd_vel_bridge,
        lidar_bridge,
        imu_bridge,
        joint_states_bridge,
        imu_converter,
        camera_bridge,

        keyboard,
        robot_state_publisher,
        rviz,
    ])
