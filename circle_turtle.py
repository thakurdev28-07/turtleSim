import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class CircleTurtle(Node):
    def __init__(self):
        super().__init__('circle_turtle')

        self.publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        self.timer = self.create_timer(0.1, self.move_circle)

    def move_circle(self):
        msg = Twist()

        # Forward speed
        msg.linear.x = 2.0

        # Turning speed
        msg.angular.z = 1.0

        self.publisher.publish(msg)

def main():
    rclpy.init()

    node = CircleTurtle()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()