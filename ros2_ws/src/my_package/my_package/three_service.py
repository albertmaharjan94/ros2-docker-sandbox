import rclpy
from my_interfaces.srv import AddThreeInts
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class ThreeService(Node):

    def __init__(self):
        super().__init__('three_service')
        self.create_service(AddThreeInts, 'add_three_ints', self.callback)

    def callback(self, request, response):
        response.sum = request.a + request.b + request.c
        self.get_logger().info('Request: %d + %d + %d' % (request.a, request.b, request.c))
        return response


def main():
    rclpy.init()
    try:
        rclpy.spin(ThreeService())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: stop without an error message


if __name__ == '__main__':
    main()
