from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, ExecuteProcess
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, TextSubstitution, Command
from ament_index_python.packages import get_package_share_directory, get_package_prefix
from launch_ros.actions import Node
from launch_ros.descriptions import ParameterValue
from launch.substitutions import  LaunchConfiguration, PathJoinSubstitution, TextSubstitution
from launch_ros.substitutions import FindPackageShare
from launch.conditions import IfCondition

import os

def generate_launch_description():

    #------------------------------- Initialize Paths ------------------------------------
    pkg_share = get_package_share_directory('shato')
    
    world_xacro = os.path.join(pkg_share, 'world', 'map.urdf.xacro')
    world_sdf = os.path.join(pkg_share, 'world', 'map.sdf')

    robot_xacro = os.path.join(pkg_share, 'robot/shato', 'robot.urdf.xacro')
    robot_sdf =Command(['xacro ', robot_xacro])

    map_scale=1

    rviz_config = os.path.join(pkg_share, 'rviz', 'shato.rviz')

    convert_world_to_sdf = ExecuteProcess(
        cmd=['xacro', world_xacro, '-o', world_sdf],
        output='screen',
    )
    
    #===================================================================


    #------------------------------- Launch arguments ---------------------------------

    rviz_launch_arg = DeclareLaunchArgument(
        'rviz', default_value='true',
        description='Open RViz.'
    )

    world_arg = DeclareLaunchArgument(
        'world', default_value=world_sdf,
        description='Name of the Gazebo world file to load'
    )

    model_arg = DeclareLaunchArgument(
        'model', default_value=robot_xacro,
        description='Name of the URDF description to load'
    )    
   
    urdf_file_path = PathJoinSubstitution([
        pkg_share,  
        "urdf",
        LaunchConfiguration('model') 
    ])
        
    #     # Define the path to your URDF or Xacro file
    # urdf_file_path = PathJoinSubstitution([
    #     pkg_share,  # Replace with your package name
    #     "urdf",
    #     LaunchConfiguration(robot_xacro)  # Replace with your URDF or Xacro file
    # ])

    #============================================================


    #------------------------------- Gazebo and robot spawn--------------------------
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py')),
        launch_arguments={'gz_args': [PathJoinSubstitution([
            pkg_share,
            'worlds',
            LaunchConfiguration('world')
        ]),
        # TextSubstitution(text=' -r -v -v1 --render-engine ogre')],
        TextSubstitution(text=' -r -v -v1')],

        'on_exit_shutdown': 'true'}.items()
    )

    x_robot= DeclareLaunchArgument( 
        'x_pos',
        default_value='-2.475'*map_scale,
    )
    y_robot = DeclareLaunchArgument( 
        'y_pos',
        default_value='5.53'*map_scale, 
    )
    z_robot = DeclareLaunchArgument( 
        'z_pos',
        default_value='0.02'*map_scale,
    )
    yaw_robot = DeclareLaunchArgument(
        'yaw', 
        default_value='-1.5708', 
    )
    spawn_robot = Node(
        package='ros_gz_sim', executable='create',
        arguments=[
            '-name', 'miarobot',
            # '-file', robot_sdf,
            '-string', robot_sdf,
            '-x', LaunchConfiguration('x_pos'),
            '-y', LaunchConfiguration('y_pos'),
            '-z', LaunchConfiguration('z_pos'),
            '-Y', LaunchConfiguration('yaw') 
        ],
        output='screen'
    )

    #============================================================


    # Launch rviz -----------------------
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', os.path.join(pkg_share, 'rviz', 'shato.rviz')],
        condition=IfCondition(LaunchConfiguration('rviz')),
        parameters=[
            {'use_sim_time': True},
        ]
    )
    #============================================================


    #------------------------------- Robot control --------------------------
    keyboard = Node(
        package='movement_control',
        executable='keyboard_gazebo',
        output='screen',
        arguments=[
            '--ros-args',
            '-r', 'cmd_vel:=/cmd_vel',
        ],
    )

    imu_converter = Node(
        package='shato',
        executable='imu_converter',
        output='screen',
    )
    jump=Node(
        package='shato',
        executable='jumpSequence',
        output='screen',
    )

    odomjump=Node(
        package='shato',
        executable='odomJump',
        output='screen',

    )
    #============================================================


    #--------------------------------- Robot state publisher --------------------------
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[
            {'robot_description': Command(['xacro', ' ', urdf_file_path]),
             'use_sim_time': True},
        ],
        remappings=[
            ('/tf', 'tf'),
            ('/tf_static', 'tf_static')
        ]
    )

    joint_state_publisher_gui_node = Node(
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
    )
    #============================================================

    #------------------------------- Bridges--------------------------

    gz_bridge_node = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        arguments=[
            "/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock",
            "/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist",
            "/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry",
            "/joint_states@sensor_msgs/msg/JointState@gz.msgs.Model",
            "/tf@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V",
            '/world/map_demo/set_pose@ros_gz_interfaces/srv/SetEntityPose' ,
            "/model/miarobot/pose@tf2_msgs/msg/TFMessage@gz.msgs.Pose_V"
                  ],
        output="screen",
        parameters=[
            {'use_sim_time': True},
        ]
    )
    
    sensors_bridge = Node(
        package='ros_gz_bridge', executable='parameter_bridge',
        arguments=[
            '/scan@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan',
            '/bno055/imu_raw@sensor_msgs/msg/Imu@gz.msgs.IMU',
            '/camera/image@sensor_msgs/msg/Image[gz.msgs.Image',
            '/camera/camera_info@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo',
            '/camera/depth_image@sensor_msgs/msg/Image[gz.msgs.Image',
            '/camera/points@sensor_msgs/msg/PointCloud2[gz.msgs.PointCloudPacked'
        ],
        output='screen',
    )

    #============================================================

    trajectory_node = Node(
        package='mogi_trajectory_server',
        executable='mogi_trajectory_server',
        name='mogi_trajectory_server',
    )

    return LaunchDescription([

        rviz_launch_arg,
        world_arg,
        model_arg,  
        convert_world_to_sdf,
#-------------------------------

        gazebo,
        x_robot,
        y_robot,
        z_robot,
        yaw_robot,
        spawn_robot,
#-------------------------------
        
        rviz_node,
#-------------------------------

        keyboard,
        imu_converter,
        jump,
        odomjump,
#------------------,-------------

        robot_state_publisher_node,
        # joint_state_publisher_gui_node,
#-------------------------------

        gz_bridge_node,
        sensors_bridge,
#-------------------------------
        # trajectory_no
    ])