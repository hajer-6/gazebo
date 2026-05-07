#!/usr/bin/env python3
import numpy as np
from sensor_msgs.msg import Imu
import math
import rclpy
from rclpy.node import Node

class IMU_handler(Node):

    def __init__(self):
        super().__init__("dead_reckoning_imu")
        self.yaw = 0.0
        self.accel = np.zeros(3)
        self.initial_yaw = None
        self.initialized = False
    def imu_callback(self , msg: Imu):
        self.accel[0] = msg.linear_acceleration.x
        self.accel[1] = msg.linear_acceleration.y
        self.accel[2] = msg.linear_acceleration.z

        qx = msg.orientation.x
        qy = msg.orientation.y
        qz = msg.orientation.z
        qw = msg.orientation.w


        siny = 2.0 *(qw * qz + qx *qy)
        cosy = 1.0 - 2.0 * (qy*qy + qz*qz)
        self.yaw = math.atan2(siny, cosy)
        # capture the first yaw reading as the zero reference
        if self.initial_yaw is None:
            self.initial_yaw = self.yaw
            self.initialized = True
        self.get_logger().info(f"yaw is {self.yaw}")

    def get_yaw(self):
        return float(self.yaw)
    
    def get_yaw_zeroed(self):
        if self.initial_yaw is None:
            return 0.0
        raw = float(self.yaw - self.initial_yaw)
        return (raw + math.pi) % (2 * math.pi) - math.pi

    def reset_yaw_zero(self):
        if self.initialized:
            self.initial_yaw = self.yaw
    
        
