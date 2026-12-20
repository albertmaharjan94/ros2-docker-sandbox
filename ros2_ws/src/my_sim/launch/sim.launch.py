"""Start Gazebo with the room and one robot."""
import os

import xacro
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare

SHARE = get_package_share_directory('my_sim')


def start(context):
    robot = context.launch_configurations['robot']  # led, arm or car

    # xacro writes the complete world. Gazebo reads the result
    world = '/tmp/room.sdf'
    with open(world, 'w') as file:
        file.write(xacro.process_file(SHARE + '/worlds/room.sdf.xacro').toxml())

    # The robot: ROBOT.urdf.xacro if you made one, else ROBOT.urdf
    urdf = SHARE + '/urdf/' + robot + '.urdf'
    if os.path.exists(urdf + '.xacro'):
        urdf += '.xacro'
    description = xacro.process_file(urdf).toxml()

    return [
        # 1. Start Gazebo with the room. -r: run at once
        IncludeLaunchDescription(
            PathJoinSubstitution([FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py']),
            launch_arguments={'gz_args': '-r ' + world, 'on_exit_shutdown': 'true'}.items(),
        ),
        # 2. Tell ROS 2 what the robot looks like
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': description, 'use_sim_time': True}],
        ),
        # 3. Put the robot in the room
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=['-topic', 'robot_description', '-name', robot],
        ),
        # 4. Connect the Gazebo topics to ROS 2 topics
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            parameters=[{'config_file': SHARE + '/config/' + robot + '.yaml'}],
        ),
    ]


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('robot', default_value='led'),
        OpaqueFunction(function=start),
    ])

