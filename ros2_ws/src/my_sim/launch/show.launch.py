# ros2_ws/src/my_sim/launch/show.launch.py

"""Show a robot in RViz. No simulator."""
from pathlib import Path

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

PACKAGE = str(Path(__file__).resolve().parent.parent)


def generate_launch_description():
    robot = LaunchConfiguration('robot')
    return LaunchDescription([
        DeclareLaunchArgument('robot', default_value='led'),
        DeclareLaunchArgument('frame', default_value='post'),
        DeclareLaunchArgument('slider', default_value='false'),

        # 1. Read the URDF and publish it
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             arguments=[[PACKAGE, '/urdf/', robot, '.urdf']]),

        # 2. Draw it, with your saved settings
        Node(package='rviz2', executable='rviz2',
             arguments=['-d', PACKAGE + '/config/robot.rviz',
                        '-f', LaunchConfiguration('frame')]),

        # 3. The slider window, only with slider:=true
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui',
             condition=IfCondition(LaunchConfiguration('slider'))),
    ])