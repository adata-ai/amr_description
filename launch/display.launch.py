"""Publish the AMR50 model and, optionally, show it in RViz."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import Command, FindExecutable, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    share = FindPackageShare('amr_description')
    xacro_file = PathJoinSubstitution(
        [share, 'robots', ['amr50_', LaunchConfiguration('variant'), '.urdf.xacro']])
    description = ParameterValue(
        Command([FindExecutable(name='xacro'), ' ', xacro_file]), value_type=str)

    return LaunchDescription([
        DeclareLaunchArgument('variant', default_value='nurse', choices=['base', 'nurse']),
        DeclareLaunchArgument('rviz', default_value='true', choices=['true', 'false']),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': description}],
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', PathJoinSubstitution([share, 'rviz', 'display.rviz'])],
            condition=IfCondition(LaunchConfiguration('rviz')),
        ),
    ])
