import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from ros_gz_interfaces.msg import Entity, Light, MaterialColor
from std_msgs.msg import Bool, ColorRGBA

YELLOW = ColorRGBA(r=1.0, g=0.8, b=0.1, a=1.0)
GREY = ColorRGBA(r=0.2, g=0.2, b=0.2, a=1.0)
BLACK = ColorRGBA(r=0.0, g=0.0, b=0.0, a=1.0)


class LedDriver(Node):

    def __init__(self):
        super().__init__('led_driver')
        self.color_pub = self.create_publisher(MaterialColor, 'led_color', 10)
        self.light_pub = self.create_publisher(Light, 'led_light', 10)
        self.create_subscription(Bool, 'led_state', self.callback, 10)

    def callback(self, msg):
        on = msg.data

        color = MaterialColor()  # the color of the bulb
        color.entity.name = 'bulb_visual'
        color.entity.type = Entity.VISUAL
        color.ambient = color.diffuse = YELLOW if on else GREY
        color.emissive = YELLOW if on else BLACK
        self.color_pub.publish(color)

        light = Light()  # the light on the floor
        light.name = 'bulb_light'
        light.type = Light.POINT
        light.diffuse = YELLOW if on else BLACK
        light.range = 6.0
        light.attenuation_constant = 0.5
        light.intensity = 1.0
        self.light_pub.publish(light)


def main():
    rclpy.init()
    try:
        rclpy.spin(LedDriver())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: stop without an error message


if __name__ == '__main__':
    main()
