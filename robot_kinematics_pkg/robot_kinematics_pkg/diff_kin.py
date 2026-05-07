#!/usr/bin/env python3

import numpy as np
from robot_kinematics_pkg.kinematics2 import Kinematics

#  Differential Drive 
class DiffDriveKinematics(Kinematics):
    def __init__(self, L , W, R):
        super().__init__( L , W , R)
        self.M_forward =  np.array([
            [R/2, R/2],
            [0,   0  ],
            [R/L, -R/L]
        ])
        self.M_inverse = (1 / R) * np.array([
            [1,  L/2],
            [1, -L/2]
        ])
    def forward(self, w):
        w = np.array(w).reshape((2, 1))
        v = self.M_forward @ w
        return float(v[0]), float(v[1]), float(v[2])

    def inverse(self, vx, vy, wz):
        v = np.array([vx, vy, wz]).reshape((3, 1))
        w = self.M_inverse @ v
        return w.flatten().tolist()

