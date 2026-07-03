import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class MultiTurtle(Node):

    def __init__(self):
        super().__init__('multi_turtle')

        self.pub1 = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.pub2 = self.create_publisher(Twist, '/turtle2/cmd_vel', 10)

        self.timer = self.create_timer(0.1, self.run)

    def run(self):

        t1 = Twist()
        t2 = Twist()

        # Turtle 1 : Big Circle
        t1.linear.x = 2.5
        t1.angular.z = 0.5

        # Turtle 2 : Small Circle
        t2.linear.x = 1.0
        t2.angular.z = -2.0

        self.pub1.publish(t1)
        self.pub2.publish(t2)

def main():
    rclpy.init()
    node = MultiTurtle()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()