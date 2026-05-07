import rclpy
from rclpy.node import Node
from robot_jump.msg import Jump

class JumpCommander(Node):  
    def __init__(self):
        super().__init__('jump_commander')  
        # Using custom message
        self.custom_pub = self.create_publisher(Jump, '/jump_command', 10)

    def send_target(self, x, y, z, jump=False):
        """Send target coordinates to robot"""
        # Using custom message
        jump_msg = Jump()  
        jump_msg.x = float(x)
        jump_msg.y = float(y)
        jump_msg.z = float(z)
        jump_msg.jump = jump
        self.custom_pub.publish(jump_msg)


def main(args=None):
    rclpy.init(args=args)
    commander = JumpCommander()  
    
    # Publish a few messages
    for i in range(5):
        commander.send_target(2.0, 4.0, 4.0, True)
        rclpy.spin_once(commander, timeout_sec=0.5)  # Let ROS process
        
    # Give it one last spin to ensure all messages are sent
    rclpy.spin_once(commander, timeout_sec=1.0)
    
    commander.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()