#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from std_msgs.msg import Float32
import math

def euler_from_quaternion(x, y, z, w):
    t0 = +2.0 * (w * x + y * z)
    t1 = +1.0 - 2.0 * (x * x + y * y)
    roll_x = math.atan2(t0, t1)
    
    t2 = +2.0 * (w * y - z * x)
    t2 = +1.0 if t2 > +1.0 else t2
    t2 = -1.0 if t2 < -1.0 else t2
    pitch_y = math.asin(t2)
    
    t3 = +2.0 * (w * z + x * y)
    t4 = +1.0 - 2.0 * (y * y + z * z)
    yaw_z = math.atan2(t3, t4)
    
    return roll_x, pitch_y, yaw_z

class ImuConverter(Node):
    def __init__(self):
        super().__init__('imu_converter')
        
        self.subscription = self.create_subscription(
            Imu,
            '/bno055/imu_raw',
            self.listener_callback,
            10)
            
        # Publish just the Yaw angle
        self.publisher_ = self.create_publisher(Float32, '/bno055/imu', 10)

    def listener_callback(self, msg):
        orientation_q = msg.orientation
        _, _, yaw = euler_from_quaternion(
            orientation_q.x,
            orientation_q.y,
            orientation_q.z,
            orientation_q.w)
            

        yaw_degrees = math.degrees(yaw)

        # Publish the yaw angle
        out_msg = Float32()
        out_msg.data = yaw_degrees
        self.publisher_.publish(out_msg)

def main(args=None):
    rclpy.init(args=args)
    node = ImuConverter()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

