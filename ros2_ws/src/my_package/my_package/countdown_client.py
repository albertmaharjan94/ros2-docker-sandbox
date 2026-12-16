import sys

import rclpy
from my_interfaces.action import Countdown
from rclpy.action import ActionClient
from rclpy.node import Node


class CountdownClient(Node):

    def __init__(self):
        super().__init__('countdown_client')
        self.client = ActionClient(self, Countdown, 'countdown')

    def feedback_callback(self, msg):
        self.get_logger().info('Remaining: %d' % msg.feedback.remaining)


def main():
    rclpy.init()
    node = CountdownClient()
    goal = Countdown.Goal()
    goal.seconds = int(sys.argv[1])
    node.client.wait_for_server()

    # 1. Send the goal. The server says if it accepts it
    future = node.client.send_goal_async(goal, feedback_callback=node.feedback_callback)
    rclpy.spin_until_future_complete(node, future)
    goal_handle = future.result()

    # 2. Wait for the result. Feedback arrives meanwhile
    future = goal_handle.get_result_async()
    rclpy.spin_until_future_complete(node, future)
    node.get_logger().info('Result: %s' % future.result().result.message)
    rclpy.shutdown()


if __name__ == '__main__':
    main()