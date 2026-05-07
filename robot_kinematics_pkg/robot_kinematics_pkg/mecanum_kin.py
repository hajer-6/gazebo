#!/usr/bin/env python3

import numpy as np
from robot_kinematics_pkg.kinematics2 import Kinematics

#  Mecanum class
class MecanumKinematics(Kinematics):
    def __init__(self , L , W , R):
        super().__init__(L , W , R)
        # matrix for  forward kinematics
        self.M_forward = (R/4) * np.array([
            [1, 1, 1, 1],
            [-1, 1, 1, -1],
            [-1/(L + W), 1/(L + W), -1/(L + W), 1/(L + W)]
        ])
        # matrix for inverse kinematics
        self.M_inverse = (1/ R) * np.array([
            [1, -1, -(L + W)],
            [1, 1, (L + W)],
            [1, 1, -(L + W)],
            [1, -1, (L + W)]
        ])
    def forward(self, w):
        w = np.array(w).reshape((4, 1))
        v = self.M_forward @ w
        return float(v[0]), float(v[1]), float(v[2])

    def inverse(self, vx, vy, wz):
        v = np.array([vx, vy, wz]).reshape((3, 1))
        w = self.M_inverse @ v
        return w.flatten().tolist()

