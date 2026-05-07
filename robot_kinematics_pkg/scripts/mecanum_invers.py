#!/usr/bin/env python3
import rclpy 
from robot_kinematics_pkg.mecanum_kin import MecanumKinematics
from scripts.Ros_node import InversNode

def main(args=None):
    rclpy.init(args = args)
    kin_model = MecanumKinematics(  L=19.5 , W=11.75 , R=3.5)
    invers = InversNode(kin_model)
    rclpy.spin(invers)
    invers.destroy_node()
    rclpy.shutdown()    
if __name__ == '__main__':
    main()
