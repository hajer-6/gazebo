#!/usr/bin/env python3
import rclpy
from pynput import keyboard
from ament_index_python.packages import get_package_share_directory
from movement_control.movement import Movement
from std_msgs.msg import String
import json
import os
import argparse

class KeyboardControllerGazebo():

   def __init__(self, movement, use_arrows=False):
      self.movement = movement 
      self.use_arrows = use_arrows
 
      
      # Load keyboard configuration
      pkg_share = get_package_share_directory('movement_control')
      path = os.path.join(pkg_share, 'config', 'k.json')
      with open(path,"r") as file:
         self.loaded_keyboard = json.load(file)
         
      self.linear_speed = self.loaded_keyboard["linear_speed"]
      self.angular_speed = self.loaded_keyboard["angular_speed"] 
      self.rotation = self.loaded_keyboard["rotation"]
      
      self.pressed_keys = set()
      self.timer = self.movement.create_timer(0.05, self.update_movement)
      
      self.jump_publisher = self.movement.create_publisher(String, '/jump_commands', 10)
  

      self.actual_jump_publisher = self.movement.create_publisher(String, '/jump_commands', 10)
      
      self.odom_jump_publisher = self.movement.create_publisher(String, '/odom_jump_commands', 10)
      
      self.jump_x = 0.0
      self.jump_y = 0.0
      self.jump_z = 0.0

   def jump_command(self, forward, right, up):
        self.jump_x += forward
        self.jump_y += right
        self.jump_z += up
        
        actual_msg = String()
        actual_msg.data = f'relative {forward} {right} {up}'
        self.actual_jump_publisher.publish(actual_msg)
        
        odom_msg = String()
        odom_msg.data = f'relative {forward} {right} {up}'
        self.odom_jump_publisher.publish(odom_msg)
        
        self.movement.get_logger().info(f'Jump command sent: forward={forward}, right={right}, up={up}')

   def increase_velocity(self):
      self.linear_speed += 0.2
      self.angular_speed += 0.2
      self.rotation += 0.2
      self.movement.get_logger().info(f"Speed increased: linear={self.linear_speed:.1f}, rotation={self.rotation:.1f}")
    
   def decrease_velocity(self):
      self.linear_speed -= 0.2
      self.angular_speed -= 0.2
      self.rotation -= 0.2
      self.movement.get_logger().info(f"Speed decreased: linear={self.linear_speed:.1f}, rotation={self.rotation:.1f}")

   def set_velocity(self, speed):
      self.linear_speed = speed
      self.angular_speed = speed
      self.rotation = speed

   def on_press(self, key):
      try:
          if hasattr(key, 'char') and key.char:
              self.pressed_keys.add(key.char)
          else:
              self.pressed_keys.add(key)
      except AttributeError:
          pass

      # Handle Special Keys immediately
      if hasattr(key, 'char'):
         char = key.char
         
         # Check for exit key
         if char == self.loaded_keyboard["keys"]["exit"]:
            self.movement.get_logger().info("Exiting keyboard control.")
            return False  # Stop the listener
         
         # Check for velocity controls
         elif char == self.loaded_keyboard["keys"]["increase velocity"]:
            self.increase_velocity()
         elif char == self.loaded_keyboard["keys"]["decrease velocity"]:
            self.decrease_velocity()
         
         elif char == self.loaded_keyboard['keys']['jump']:  
            self.jump_command(0.4, 0, 0.4)
         
        
      elif key == keyboard.Key.esc:
         self.movement.get_logger().info("Exiting keyboard control.")
         return False  # Stop the listener

   def on_release(self, key):
      try:
          if hasattr(key, 'char') and key.char:
              if key.char in self.pressed_keys:
                  self.pressed_keys.remove(key.char)
          else:
              if key in self.pressed_keys:
                  self.pressed_keys.remove(key)
      except (AttributeError, KeyError):
          pass

   def update_movement(self):
      dx, dy, dz = 0.0, 0.0, 0.0
      
      # Determine keys for movement
      forward_key = self.loaded_keyboard["keys"]["forward"]
      backward_key = self.loaded_keyboard["keys"]["backward"]
      left_key = self.loaded_keyboard["keys"]["left"]
      right_key = self.loaded_keyboard["keys"]["right"]
      rot_left_key = self.loaded_keyboard["keys"]["left rotation"]
      rot_right_key = self.loaded_keyboard["keys"]["right rotation"]
      stop_key = self.loaded_keyboard["keys"]["stop"]

      if (stop_key in self.pressed_keys) or (keyboard.Key.space in self.pressed_keys):
           self.movement.move(0.0, 0.0, 0.0)
           return

      # Linear Movement
      if (forward_key in self.pressed_keys) or (self.use_arrows and keyboard.Key.up in self.pressed_keys):
          dx += self.linear_speed
      if (backward_key in self.pressed_keys) or (self.use_arrows and keyboard.Key.down in self.pressed_keys):
          dx -= self.linear_speed

      if (left_key in self.pressed_keys) or (self.use_arrows and keyboard.Key.left in self.pressed_keys):
          dy += self.linear_speed 
      if (right_key in self.pressed_keys) or (self.use_arrows and keyboard.Key.right in self.pressed_keys):
          dy -= self.linear_speed 

      if rot_left_key in self.pressed_keys:
          dz += self.rotation
      if rot_right_key in self.pressed_keys:
          dz -= self.rotation
          
      self.movement.move(dx, dy, dz)

   def run(self):
        listener = keyboard.Listener(on_press=self.on_press, on_release=self.on_release)
        listener.start()
        
        self.movement.get_logger().info("Gazebo Keyboard Control Started.")
        self.movement.get_logger().info("Controls:")
        self.movement.get_logger().info("  WASD/Arrows - Move")
        self.movement.get_logger().info("  Q/E - Rotate")
        self.movement.get_logger().info("  Space - Stop")
        self.movement.get_logger().info("  J - Send jump command (0.4, 0, 0.4)")
        self.movement.get_logger().info("  ESC/q - Exit")
        
        try:
            rclpy.spin(self.movement)
        except KeyboardInterrupt:
            pass
        finally:
            listener.stop()

def main(args=None):
   parser = argparse.ArgumentParser(add_help=False)
   parser.add_argument(
      '--use-arrows',
      action='store_true',
   )
   parsed_args, _ = parser.parse_known_args(args=args)

   rclpy.init(args=args)

   use_arrows = parsed_args.use_arrows

   move = Movement()
   node = KeyboardControllerGazebo(move, use_arrows=use_arrows)

   node.run()

   # Clean shutdown
   move.destroy_node()
   rclpy.shutdown()

if __name__ == '__main__':
    main()