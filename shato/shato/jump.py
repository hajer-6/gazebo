#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from tf2_msgs.msg import TFMessage
from ros_gz_interfaces.srv import SetEntityPose
from transforms3d.euler import quat2euler
from transforms3d.quaternions import rotate_vector

class JumpModule: 
    def __init__(self, node, robot_name='miarobot', world_name='map_demo'):

        self.node = node
        self.robot_name = robot_name
        self.world_name = world_name
        self.current_pose = None
        self.pending_futures = []
        
        # Create subscriber for pose
        self.pose_sub = self.node.create_subscription(
            TFMessage,
            f'/model/{robot_name}/pose',
            self.pose_callback,
            10)
        
        # Create service client
        self.client = self.node.create_client(
            SetEntityPose, 
            f'/world/{world_name}/set_pose'
        )
        
        # Wait for service 
        if not self.client.wait_for_service(timeout_sec=1.0):
            self.node.get_logger().warn('SetEntityPose service not available')
        
        # Create timer to check pending futures
        self.timer = self.node.create_timer(0.1, self.check_futures)
    
    def pose_callback(self, msg):
        if not msg.transforms:
            return
        
        for transform in msg.transforms:
            if (transform.header.frame_id == self.world_name and 
                transform.child_frame_id == self.robot_name):
                self.current_pose = {
                    'position': {
                        'x': transform.transform.translation.x,
                        'y': transform.transform.translation.y,
                        'z': transform.transform.translation.z
                    },
                    'orientation': {
                        'x': transform.transform.rotation.x,
                        'y': transform.transform.rotation.y,
                        'z': transform.transform.rotation.z,
                        'w': transform.transform.rotation.w
                    }
                }
                return
    
    def get_orientation_quat(self):
        if not self.current_pose:
            return [1, 0, 0, 0]
        return [self.current_pose['orientation']['w'],
                self.current_pose['orientation']['x'],
                self.current_pose['orientation']['y'],
                self.current_pose['orientation']['z']]
    
    def get_yaw(self):
        quat = self.get_orientation_quat()
        euler = quat2euler(quat)
        return euler[2]
    
    def is_ready(self):
        return self.current_pose is not None and self.client.service_is_ready()
    
    def check_futures(self):
        """Timer  to check pending futures"""
        completed = []
        for i, (future, direction_name) in enumerate(self.pending_futures):
            if future.done():
                if future.result() is not None:
                    self.node.get_logger().info(f' Move successful')
                else:
                    self.node.get_logger().error(f' Move failed')
                    if future.exception():
                        self.node.get_logger().error(f'Exception')
                completed.append(i)
        
        for i in reversed(completed):
            self.pending_futures.pop(i)
    
    def move_relative(self, forward, right, up, direction_name="custom"):
        self.node.get_logger().info(f'Moving: forward={forward}, right={right}, up={up}')
        
        if not self.current_pose:
            self.node.get_logger().error('No pose data')
            return False
        
        if not self.client.service_is_ready():
            self.node.get_logger().error('SetEntityPose service not ready')
            return False
        
        # Get current orientation quaternion [w, x, y, z]
        quat = self.get_orientation_quat()
        
        # Convert right to left 
        left = -right
        
        local_vector = [forward, left, up]
        
        # Rotate vector from robot frame to world frame
        world_vector = rotate_vector(local_vector, quat)
        
        # Create request
        request = SetEntityPose.Request()
        request.entity.name = self.robot_name
        
        # Set new position
        request.pose.position.x = self.current_pose['position']['x'] + world_vector[0]
        request.pose.position.y = self.current_pose['position']['y'] + world_vector[1]
        request.pose.position.z = self.current_pose['position']['z'] + world_vector[2]
        
        # Preserve orientation
        request.pose.orientation.x = self.current_pose['orientation']['x']
        request.pose.orientation.y = self.current_pose['orientation']['y']
        request.pose.orientation.z = self.current_pose['orientation']['z']
        request.pose.orientation.w = self.current_pose['orientation']['w']
        
        # Call service asynchronously
        future = self.client.call_async(request)
        self.pending_futures.append((future, direction_name))
        
        self.node.get_logger().info(f'Move request sent: {direction_name}')
        return True