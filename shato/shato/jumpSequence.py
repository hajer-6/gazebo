#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from shato.jump import JumpModule

class JumpNode(Node):    
    def __init__(self):
        super().__init__('jump_node')
        
        # Initialize the jump module
        self.jump = JumpModule(self, robot_name='miarobot', world_name='map_demo')
        
        # Subscribe to jump commands
        self.command_sub = self.create_subscription(
            String,
            '/jump_commands',
            self.command_callback,
            10)
        
    def command_callback(self, msg):
        """Handle jump commands"""
        command = msg.data
        parts = command.split()
        
        if not parts:
            return

        cmd = parts[0]
        
        if cmd == 'relative' and len(parts) == 4:

            try:
                forward = float(parts[1])
                right = float(parts[2])
                up = float(parts[3])
                self.jump.move_relative(forward, right, up, 'command')
            except ValueError:
                self.get_logger().error('Invalid numbers ')
        
       
        else:
            self.get_logger().error(f'Unknown command')
    
    def status_callback(self):
        """Periodic status check"""
        if not self.jump.is_ready():
            self.get_logger().warn('Jump module not ready')

def main():
    rclpy.init()
    node = JumpNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()