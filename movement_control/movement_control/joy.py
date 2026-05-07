from abc import ABC, abstractmethod
from sensor_msgs.msg import Joy
from rclpy.node import Node

class AbstractJoy(Node):
    def __init__(self):
        super().__init__('joy_node')  
        self.axes = []
        self.buttons = []
        self.create_subscription(Joy, '/joy', self.joy_callback, 10)
        # self.get_logger().info("end of joy init")


    @abstractmethod
    def update_axes(self, axes):
        pass

    @abstractmethod
    def update_buttons(self, buttons):
        pass

    def joy_callback(self, msg):
        # self.get_logger().info("Joy message received")
        self.update_axes(msg.axes)
        self.update_buttons(msg.buttons)



    def print_start(self):
        self.get_logger().info("start the ps4")