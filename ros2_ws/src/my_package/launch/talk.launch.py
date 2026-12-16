from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    node1 = Node(
                package='my_package',
                executable='my_action_server',
                name='countdown_server'
            )
    return LaunchDescription([
        node1,
        Node(
            package='my_package',
            executable='my_action_client',
            name='countdown_client',
            output='screen',
            arguments=['5']  # Pass the countdown seconds as an argument
        ),
    ])