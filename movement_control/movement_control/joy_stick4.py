# joy_stick4.py
from movement_control.joy import AbstractJoy

class joy_stick4(AbstractJoy):
    def __init__(self):
        super().__init__()

        # Buttons
        self.triangle = 0
        self.circle = 0
        self.cross_btn = 0
        self.square = 0
        self.forward_btn = 0
        self.backward_btn = 0
        self.left_btn = 0
        self.right_btn = 0
        self.left_stick_btn = 0
        self.right_stick_btn = 0
        self.L1 = 0
        self.R1 = 0
        self.share = 0
        self.options = 0
        self.ps_start = 0

        # Axes
        self.left_stick_Y = 0.0
        self.left_stick_X= 0.0
        self.right_stick_Y = 0.0
        self.right_stick_X= 0.0
        self.L2 = 1.0
        self.R2 = 1.0

    # //////////////////////update button states //////////////////////////
    def update_buttons(self, buttons):
        #self.get_logger().info("update buttons")
        
        self.cross_btn = buttons[0]
        self.circle = buttons[1]
        self.triangle = buttons[2]
        self.square = buttons[3]
        self.L1 = buttons[4]
        self.R1 = buttons[5]
        self.share = buttons[8]
        self.options = buttons[9]
        self.ps_start = buttons[10]
        self.left_stick_btn = buttons[11]
        self.right_stick_btn = buttons[12]

    # //////////////////////update axes states //////////////////////////
    def update_axes(self, axes):
       # self.get_logger().info("update axis ")

        self.left_stick_X = axes[1]
        self.left_stick_Y = axes[0]
        self.right_stick_Y = axes[3]
        self.right_stick_X= axes[4]
        self.L2 = axes[2]
        self.R2 = axes[5]

        self.left_btn = 1 if axes[6] == 1.0 else 0
        self.right_btn = 1 if axes[6] == -1.0 else 0
        self.forward_btn = 1 if axes[7] == 1.0 else 0
        self.backward_btn = 1 if axes[7] == -1.0 else 0

    
    def joy_callback(self, msg):
        #self.get_logger().info("Joy  received to call back")
        super().joy_callback(msg) 

def main(args=None):
    import rclpy
    rclpy.init(args=args)
    node = joy_stick4()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()