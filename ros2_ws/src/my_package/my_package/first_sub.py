import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String

class FirstSubscriber(Node):
    def __init__(self):
        super().__init__('first_subscriber')
        self.create_subscription(String, 'first_topic', self.listener_callback, 10)

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)

def main():
    rclpy.init()
    try:
        rclpy.spin(FirstSubscriber())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: stop without an error message

if __name__ == '__main__':
    main()