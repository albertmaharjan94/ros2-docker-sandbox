import sys

import rclpy
from example_interfaces.srv import AddTwoInts
from rclpy.node import Node

class FirstServiceClient(Node):
    def __init__(self):
        super().__init__('first_service_client')
        self.client = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting...')

    def send_request(self, a, b):
        request = AddTwoInts.Request()
        request.a = a
        request.b = b
        return self.client.call_async(request)  # returns at once, the answer comes later


def main():
    rclpy.init()
    a, b = int(sys.argv[1]), int(sys.argv[2])
    node = FirstServiceClient()
    future = node.send_request(a, b)
    rclpy.spin_until_future_complete(node, future)  # wait for the answer
    node.get_logger().info('%d + %d = %d' % (a, b, future.result().sum))
    rclpy.shutdown()


if __name__ == '__main__':
    main()