from geometry_msgs.msg import Twist
import rclpy
from rclpy.node import Node

class Movement(Node):
    def __init__(self):
        super().__init__('movement_node')
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)
        self.last_twist = Twist()
        self.dx = 0.0
        self.dy = 0.0
        self.dz = 0.0
        
        self.set_velocity(0,0,0)
   

    def publish_cmd_vel(self, linear_x=0.0, linear_y=0.0, angular_z=0.0):
        twist = Twist()
        twist.linear.x = float(linear_x)
        twist.linear.y = float(linear_y)
        twist.angular.z = float(angular_z)
        self.publisher_.publish(twist)
        self.get_logger().info(
            f"cmd_vel -> linear.x: {linear_x:.2f}, linear.y: {linear_y:.2f}, angular.z: {angular_z:.2f}"
        )
    
    # def publish_cmd_vel(self):
    #     twist = Twist()
    #     twist.linear.x = float(self.dx)
    #     twist.linear.y = float(self.dy)
    #     twist.angular.z = float(self.dz)
        # self.get_logger().info(f"pub x: {self.dx} y:{self.dy} z:{self.dz}")
        # self.get_logger().info(f"pub twist  x: { twist.linear.x} y:{ twist.linear.y} z:{twist.angular.z }")
#        self.publisher_.publish(twist)
        # self.get_logger().info(
        #     f"cmd_vel -> linear.x: {self.dx:.2f}, linear.y: {self.dy:.2f}, angular.z: {self.dz:.2f}"
        # )

    

    # ///////////////////////////////////// Base move ///////////////////////////////////////
    # def move(self, dx, dy, dz):
    #     self.publish_cmd_vel(dx, dy, dz)

    #//////////////////////////////////// Copy1///////////////////////////////// 
    # def move_scaled(self, dx, dy, dz, linear_scale=1.0, angular_scale = 1.0):
    #     # self.get_logger().info("move_scaled")
    #     dx *= linear_scale
    #     dy *= linear_scale
    #     dz *= angular_scale
    #     self.publish_cmd_vel(dx, dy, dz)

    #/////////////////////////////////Copy 2///////////////////////////////////////////
      
    # def move_accelerated(self, dx, dy, dz, accel_factor):
    #      self.get_logger().info(f"move_accelerated: dx={dx}, dy={dy}, dz={dz}, accel={accel_factor}")
    #      dx *= accel_factor
    #      dy *= accel_factor
    #      dz *= accel_factor
    #      self.publish_cmd_vel(dx, dy, dz)


# ///////////////////copies with difrent parameters /////////////////////
    def move_x(self , dx):
         self.publish_cmd_vel(dx, 0.0, 0.0)

    def move_y(self , dy):
        self.publish_cmd_vel(0.0, dy, 0.0)

    def move_z(self , dz):
        self.publish_cmd_vel(0.0, 0.0, dz)

    def move_xy(self , dx , dy ):
        self.publish_cmd_vel(dx, dy, 0.0)
    
    def move_xz(self , dx , dz ):
        self.publish_cmd_vel(dx, 0.0, dz)

    def move_yz(self ,  dy , dz ):
        self.publish_cmd_vel(0.0, dy, dz)

    def move(self,dx,dy,dz):
        self.publish_cmd_vel(dx, dy, dz)

    

    # ---//////////////// Stop////////////// ---

    # --- Start message ---
   

    def stop(self):
        self.publish_cmd_vel(0.0, 0.0, 0.0)

    def set_velocity_X_scale(self , dx , linear_scale = 1):
        self.dx =dx * linear_scale
        # self.get_logger().info(f"set y : {self.dy} set x : {self.dx}")
        
 
    def set_velocity_Y_scale(self , dy , linear_scale = 1):

        self.dy = dy *linear_scale
        # self.get_logger().info(f"set y : {self.dy}  set x : {self.dx}")

    def set_velocity_Z_scale(self , dz, linear_scale = 1):
        self.dz =dz* linear_scale





    def set_velocity(self, dx=0.0, dy=0.0, dz=0.0):
        self.dx = dx
        self.dy = dy
        self.dz = dz


    def set_velocity_X(self , dx):
        self.dx = dx 

    def set_velocity_Y(self , dy):
        self.dy = dy
        # self.dx = dx 

    def set_velocity_Z(self , dz):
        self.dz = dz 


    def set_velocity_XY(self , dx , dy):
        self.dx = dx 
        self.dy = dy 
        
    def get_velocity_X(self):
        return self.dx
        

    def get_velocity_Y(self):
        return self.dy 
    
    def get_velocity_Z(self):
        return self.dz








 




  
def main(args=None):
    rclpy.init(args=args)
    node = Movement()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()













