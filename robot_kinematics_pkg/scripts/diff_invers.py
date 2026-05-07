#!/usr/bin/env python3
import rclpy 
from robot_kinematics_pkg.diff_kin import DiffDriveKinematics
from scripts.Ros_node import InversNode

def main(args=None):
    rclpy.init(argys = args)
    kin_model = DiffDriveKinematics(W=0.15, R=0.05)
    invers = InversNode(kin_model)
    rclpy.spin(invers)
    invers.destroy_node()
    rclpy.shutdown()    
if __name__ == '__main__':
    main()