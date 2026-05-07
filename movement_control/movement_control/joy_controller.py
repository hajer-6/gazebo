import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from geometry_msgs.msg import Twist
from movement_control.movement import Movement
from movement_control.joy_stick4 import joy_stick4
from ament_index_python.packages import get_package_share_directory

import json
import os

class JoyController(Node):
    def __init__(self, move, joy):
        super().__init__('joy_controller_node')
        self.movement = move
        self.joystick = joy
        self. X_flag = 0 
        self.Y_flag = 0 
        self.rotation_flag = 0 

        # ///////////////// JSON setup //////////////////
        pkg_share = get_package_share_directory('movement_control')

        path = os.path.join(pkg_share, 'config', 'joy_scontroller.json')
        with open(path,"r") as file:
         self.loaded_keyboard= json.load(file)

        # Safely handle 'keys' section
        self.keymap = self.loaded_keyboard.get("keys")
        if not self.keymap:
            self.keymap = {}

        self.L1_scale = self.keymap.get("L1_scale", [1])[0]
        self.R1_scale = self.keymap.get("R1_scale", [1])[0]

         
    # //////////////////Input handling/////////////////
    def handle_input(self, buttonName, value):
        if buttonName not in self.keymap:
            return
        actions = self.keymap[buttonName]
        for action in actions:

               
            if action == "forward":
                self.X_flag =1 
                if self.joystick.L1:
                    self.movement.set_velocity_X_scale(value, self.L1_scale)
                elif self.joystick.R1:
                    self.movement.set_velocity_X_scale(value, self.R1_scale)
                else:
                    self.movement.set_velocity_X_scale(value)
                

            elif action == "backward":
                self.X_flag =1 
                if self.joystick.L1:
                    self.movement.set_velocity_X_scale(-value, self.L1_scale)
                elif self.joystick.R1:
                    self.movement.set_velocity_X_scale(-value, self.R1_scale)
                else:
                    self.movement.set_velocity_X_scale(-value)
                    

            if action == "left": 
                self.Y_flag = 1

                if self.joystick.L1:
                    self.movement.set_velocity_Y_scale(value, self.L1_scale)
                elif self.joystick.R1:
                    self.movement.set_velocity_Y_scale(value, self.R1_scale)
                else:
                    self.movement.set_velocity_Y_scale(value)

            elif action == "right":
                self.Y_flag =1 
                if self.joystick.L1:
                    self.movement.set_velocity_Y_scale(-value, self.L1_scale)
                elif self.joystick.R1:
                    self.movement.set_velocity_Y_scale(-value, self.R1_scale)
                else:
                    self.movement.set_velocity_Y_scale(-value)


            if action == "rotation":
                self.rotation_flag =1
                self.movement.set_velocity_Z_scale(value)

            
            

    # ///////////////////// Check controls/////////////////////////
    def check_buttons(self):
      if self.joystick.triangle :
        self.handle_input("triangle", self.joystick.triangle)
      if self.joystick.cross_btn :
        self.handle_input("cross", self.joystick.cross_btn)
      if self.joystick.square :
        self.handle_input("square", self.joystick.square)
      if self.joystick.circle :
        self.handle_input("circle", self.joystick.circle)

      if self.joystick.forward_btn :
        self.handle_input("UP_arrow", self.joystick.forward_btn)
      if self.joystick.backward_btn :
        self.handle_input("backward_arrow", self.joystick.backward_btn)
      if self.joystick.left_btn :
        self.handle_input("left_arrow", self.joystick.left_btn)
      if self.joystick.right_btn :
        self.handle_input("right_arrow", self.joystick.right_btn)


        
    
    
          
        # /qqqq
    def check_axis(self):
      

        # ////qqqq
      if self.joystick.left_stick_Y :
        self.handle_input("left_stick_Y", self.joystick.left_stick_Y)
      if self.joystick.left_stick_X :
        self.handle_input("left_stick_X", self.joystick.left_stick_X)
      if self.joystick.L2 < 1 :
        self.handle_input("L2", -self.joystick.L2)
      if self.joystick.R2 < 1 :
        self.handle_input("R2", self.joystick.R2)
      if self.joystick.right_stick_Y  :
        self.handle_input("right_stick_Y", self.joystick.right_stick_Y)
      if self.joystick.right_stick_X  :
        self.handle_input("right_stick_X", -self.joystick.right_stick_Y)

      
    def check_flags (self):
        if self.X_flag != 1 :
          self.movement.set_velocity_X(0)
        if self.Y_flag !=1 :
          self.movement.set_velocity_Y(0)
        if self.rotation_flag != 1 :
          self.movement.set_velocity_Z(0)
        self.rotation_flag = 0
        self.X_flag = 0
        self.Y_flag = 0
               
        



# ////////////////////////////Main ///////////////////////
def main(args=None):
    rclpy.init(args=args)
    movement = Movement()
    joystick = joy_stick4()
    node = JoyController(movement, joystick)

    while True:
        node.check_buttons()
        node.check_axis()
        node.check_flags()
        node.movement.publish_cmd_vel()
        rclpy.spin_once(node.joystick, timeout_sec=0.08)
        

        # node.destroy_node()
        # rclpy.shutdown()

if __name__ == '__main__':
    main()
