#!/usr/bin/env python3
import math
import numpy as np
import rclpy
from rclpy.time import Time
from robot_kinematics_pkg.mecanum_kin import MecanumKinematics
from .IMU_class import IMU_handler
from rclpy.node import Node



class DeadReckoning(Node):
    def __init__(self, kinematics, imu_handler, imu=True):
        super().__init__("dead_reckoning_enc")
        self.kin = kinematics
        self.imu = imu_handler
        self.state = np.zeros(3)  # x, y, theta
        self.prev_time = None
        self.theta = 0
        self.imu_yaw_offset = None
        self.imu = imu 

    def update_from_encoders(self, wheel_velocity, current_time):

        if self.prev_time is None:
            self.prev_time = current_time
            return

        dt = (current_time - self.prev_time).nanoseconds * 1e-9
        if dt <= 0:
            return

        v = self.kin.forward(wheel_velocity)
        vx = v[0]
        vy = v[1]
        wz = v[2]  #angle from kinematics, added only for no_imu case
        #print(wz)
        theta_old = float(self.state[2])

        v_x_world = vx * np.cos(theta_old) - vy * np.sin(theta_old)
        v_y_world = vx * np.sin(theta_old) + vy * np.cos(theta_old)

        x = float(self.state[0]) + v_x_world * dt
        y = float(self.state[1]) + v_y_world * dt

        if not self.imu:
            self.theta = float(self.state[2]) + wz * dt
            if self.theta > np.pi or self.theta < -np.pi:
                self.theta = (self.theta + np.pi) % (2 * np.pi) - np.pi
        else:
            try:
                imu_yaw = float(self.imu.get_yaw_zeroed())
            except Exception:
                imu_yaw = float(self.imu.get_yaw())
                if self.imu_yaw_offset is None:
                    self.imu_yaw_offset = imu_yaw
                imu_yaw = imu_yaw - self.imu_yaw_offset
            self.theta = imu_yaw
            self.theta = (self.theta + np.pi) % (2 * np.pi) - np.pi

# wrap angle

        theta_degree = (self.theta * (180 / math.pi))
        self.state = np.array([x, y, self.theta])
        self.prev_time = current_time
        self.get_logger().info(f"{self.state}")
        
        

    def get_position(self):
        return float(self.state[0]), float(self.state[1])

    def get_state(self):
        return float(self.state[0]), float(self.state[1]), float(self.state[2])

    def get_angle(self): 
        return float(self.state[2])
