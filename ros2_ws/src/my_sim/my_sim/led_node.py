import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_msgs.msg import Bool, ColorRGBA
from std_srvs.srv import SetBool
from visualization_msgs.msg import Marker

YELLOW = ColorRGBA(r=1.0, g=0.8, b=0.1, a=1.0)
GREY = ColorRGBA(r=0.2, g=0.2, b=0.2, a=1.0)

class LedNode(Node):
    def __init__(self):
        super().__init__('led_node')
        self.on = False
        self.create_service(SetBool, 'set_led', self.set_led)
        self.marker_pub = self.create_publisher(Marker, 'led_marker', 10)
        self.state_pub = self.create_publisher(Bool, 'led_state', 10)
        self.create_timer(1.0, self.show)
        # try to make this led blink

    def set_led(self, request, response):
        self.on = request.data  # true or false, from the caller
        self.show()
        response.success = True
        response.message = 'LED on' if self.on else 'LED off'
        self.get_logger().info(response.message)
        return response

    def show(self):
        marker = Marker()  # a shape that RViz draws
        marker.header.frame_id = 'bulb'  # at the place of this link
        marker.type = Marker.SPHERE
        marker.scale.x = marker.scale.y = marker.scale.z = 0.42
        marker.color = YELLOW if self.on else GREY
        self.marker_pub.publish(marker)
        self.state_pub.publish(Bool(data=self.on))


def main():
    rclpy.init()
    try:
        rclpy.spin(LedNode())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: stop without an error message


if __name__ == '__main__':
    main()
