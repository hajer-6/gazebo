#!/usr/bin/env python3
import rclpy 
from robot_kinematics_pkg.diff_kin import DiffDriveKinematics
from scripts.Ros_node import ForwardNode

def main(args=None):
    rclpy.init(argys = args)
    kin_model = DiffDriveKinematics(W=0.15, R=0.05)
    forward = ForwardNode(kin_model)
    rclpy.spin(forward)
    forward.destroy_node()
    rclpy.shutdown()    
if __name__ == '__main__':
    main()