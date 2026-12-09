import rclpy
from example_interfaces.srv import AddTwoInts
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node

class FirstService(Node):

    def __init__(self):
        super().__init__('first_service')
        self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info('Request: %d + %d' % (request.a, request.b))
        return response


def main():
    rclpy.init()
    try:
        rclpy.spin(FirstService())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: stop without an error message


if __name__ == '__main__':
    main()