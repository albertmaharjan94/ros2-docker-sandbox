import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String

class ParamTalker(Node):

    def __init__(self):
        super().__init__('param_talker')
        self.declare_parameter('greeting', 'Hello')  # name and default value
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        greeting = self.get_parameter('greeting').value  # read it every time
        msg = String()
        msg.data = greeting
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)


def main():
    rclpy.init()
    try:
        rclpy.spin(ParamTalker())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: stop without an error message


if __name__ == '__main__':
    main()
