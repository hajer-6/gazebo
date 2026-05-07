import rclpy
from rclpy.node import Node
from pynput import keyboard
from ament_index_python.packages import get_package_share_directory
from movement_control.movement import Movement
import json
import os
import argparse






class KeyboardController():

   def __init__(self,movement, use_arrows=False):
      self.movement = movement 
      self.use_arrows = use_arrows
      pkg_share = get_package_share_directory('movement_control')
      path = os.path.join(pkg_share, 'config', 'k.json')
      with open(path,"r") as file:
         self.loaded_keyboard= json.load(file)
         
      self.linear_speed=self.loaded_keyboard["linear_speed"]
      self.angular_speed=self.loaded_keyboard["angular_speed"] 
      self.rotation=self.loaded_keyboard["rotation"]
      



   def increase_velocity(self):
      self.linear_speed+=0.2
      self.angular_speed+=0.2
      self.rotation+=0.2
    
   def decrease_velocity(self):
      self.linear_speed-=0.2
      self.angular_speed-=0.2
      self.rotation-=0.2

   def set_velocity(self,speed):
      self.linear_speed=speed
      self.angular_speed=speed
      self.rotation=speed
   


   def on_press(self, key):
      dx, dy, dz = 0.0, 0.0, 0.0
      
      if not self.use_arrows:
       if hasattr(key, 'char'):
         if key.char == self.loaded_keyboard["keys"]["forward"]:
            self.movement.move_x(self.linear_speed)
            self.movement.get_logger().info("forward")
         elif key.char == self.loaded_keyboard["keys"]["backward"]:
            self.movement.move_x(-self.linear_speed)
            self.movement.get_logger().info("back")
         elif key.char == self.loaded_keyboard["keys"]["left"]:
            self.movement.move_y(-self.linear_speed)
            self.movement.get_logger().info("left")
         elif key.char == self.loaded_keyboard["keys"]["right"]:
            self.movement.move_y(self.linear_speed)
            self.movement.get_logger().info("right")
         elif key.char==self.loaded_keyboard["keys"]["right rotation"]:
            self.movement.move_z(self.rotation)
            self.movement.get_logger().info("right rotation")
         elif key.char==self.loaded_keyboard["keys"]["left rotation"]:
            self.movement.move_z(-self.rotation)
            self.movement.get_logger().info("left rotation")
         elif key.char==self.loaded_keyboard["keys"]["stop"]:
            self.movement.move(0.0, 0.0, 0.0)
            self.movement.get_logger().info("Stopped")
         elif key == self.loaded_keyboard["keys"]["exit"]:
            self.movement.get_logger().info("Exiting keyboard control.")
            rclpy.shutdown()
         
                
      else:
         if key == keyboard.Key.up:
            self.movement.move_x(self.linear_speed)
            self.movement.get_logger().info("forward") 
         elif key == keyboard.Key.left:
            self.movement.move_y(-self.linear_speed)
            self.movement.get_logger().info("left")
         elif key == keyboard.Key.right:
            self.movement.move_y(self.linear_speed)
            self.movement.get_logger().info("right")
         elif key ==keyboard.Key.down:
            self.movement.move_x(-self.linear_speed)
            self.movement.get_logger().info("back")
         elif key == keyboard.Key.space:
            self.movement.move(0.0, 0.0, 0.0)
            self.movement.get_logger().info("Stopped")
         elif key == keyboard.Key.esc:
            self.movement.get_logger().info("Exiting keyboard control.")
            rclpy.shutdown()


      if hasattr(key, 'char'):
         if key.char==self.loaded_keyboard["keys"]["increase velocity"]:
               self.increase_velocity()
               self.movement.get_logger().info("inc velocity")

         elif  key.char==self.loaded_keyboard["keys"]["decrease velocity"]:
               self.decrease_velocity()
               self.movement.get_logger().info("dec velocity")
         
        

   def run(self):
        listener = keyboard.Listener(on_press=self.on_press)
        listener.start()
        rclpy.spin(self.movement)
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
   node = KeyboardController(move, use_arrows=use_arrows)

   node.run()

   # Clean shutdown (main is not a Node)
   move.destroy_node()
   rclpy.shutdown()


if __name__ == '__main__':
    main()
       