from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='movement_control',
            executable='joy_controller', 
            name='joy_controller',
            output='screen'
        ),
        Node(
            package='joy',
            executable='joy_node', 
            name='joy_node',
            output='screen'
        ),
        
    ])
