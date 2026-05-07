#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from std_msgs.msg import String

class OdomJump(Node):
    def __init__(self):
        super().__init__('odom_jump')
        
        self.subscription = self.create_subscription(Odometry, '/odom', self.odom_callback, 10)
        self.odom_publisher = self.create_publisher(Odometry, '/odomJump', 10) 
        
        self.jump_subscription = self.create_subscription(String, '/odom_jump_commands', self.jump_callback, 10)

        self.jump_x = 0.0
        self.jump_y = 0.0
        self.jump_z = 0.0
        
        self.get_logger().info('OdomJump node initialized - listening to /odom_jump_commands')

    def odom_callback(self, msg):
        new_msg = Odometry()
        new_msg.header = msg.header
        new_msg.child_frame_id = msg.child_frame_id  
        new_msg.pose.pose.position.x = msg.pose.pose.position.x + self.jump_x
        new_msg.pose.pose.position.y = msg.pose.pose.position.y + self.jump_y
        new_msg.pose.pose.position.z = msg.pose.pose.position.z + self.jump_z
        
        new_msg.pose.pose.orientation = msg.pose.pose.orientation
        new_msg.pose.covariance = msg.pose.covariance
        new_msg.twist = msg.twist
        self.odom_publisher.publish(new_msg)

    def jump_callback(self, msg):
        try:
            parts = msg.data.split()
            if len(parts) == 4 and parts[0] == 'relative':
                forward = float(parts[1])
                right = float(parts[2])
                up = float(parts[3])
                
                self.jump_x += forward
                self.jump_y += right
                self.jump_z += up
                
                self.get_logger().info(f'Odom jump applied: forward={forward}, right={right}, up={up}')
        except Exception as e:
            self.get_logger().error(f'Error processing jump: {e}')

def main(args=None):
    rclpy.init(args=args)
    node = OdomJump()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()