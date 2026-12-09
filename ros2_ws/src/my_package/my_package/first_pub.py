import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import String

class FirstPublisher(Node):
    def __init__(self):
        super().__init__('first_publisher') # node ko namm
        self.pub = self.create_publisher(String, 'first_topic', 10) # topic ko naam
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.i = 0
        
    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.pub.publish(msg) # publish data to topic
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

def main():
    rclpy.init()
    node = FirstPublisher()
    try:
        rclpy.spin(node)
    except ExternalShutdownException:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
if __name__ == '__main__':
    main()