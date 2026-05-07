#!/usr/bin/env python3
import rclpy
from robot_kinematics_pkg.mecanum_kin import MecanumKinematics
from scripts.Ros_node import ForwardNode

def main(args = None):
    rclpy.init(args=args)
    kin_model = MecanumKinematics(L=0.195 , W=0.12 , R=0.035)
    forward = ForwardNode(kin_model)
    rclpy.spin(forward)
    forward.destroy_node()
    rclpy.shutdown()    
if __name__ == '__main__':
    main()