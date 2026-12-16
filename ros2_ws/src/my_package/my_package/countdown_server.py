import time

import rclpy
from my_interfaces.action import Countdown
from rclpy.action import ActionServer
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class CountdownServer(Node):

    def __init__(self):
        super().__init__('countdown_server')
        ActionServer(self, Countdown, 'countdown', self.execute_callback)

    def execute_callback(self, goal_handle):
        self.get_logger().info('Goal: count down from %d' % goal_handle.request.seconds)
        feedback = Countdown.Feedback()
        for remaining in range(goal_handle.request.seconds, 0, -1):
            feedback.remaining = remaining
            goal_handle.publish_feedback(feedback)  # progress, while the job runs
            time.sleep(1)
        goal_handle.succeed()
        result = Countdown.Result()
        result.message = 'Done!'
        return result


def main():
    rclpy.init()
    try:
        rclpy.spin(CountdownServer())
    except (KeyboardInterrupt, ExternalShutdownException):
        pass  # Ctrl+C: stop without an error message


if __name__ == '__main__':
    main()