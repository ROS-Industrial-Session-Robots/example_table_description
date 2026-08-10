from launch import LaunchDescription
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    description_file = PathJoinSubstitution(
        [
            FindPackageShare('example_table_description'),
            'urdf',
            'table_example.urdf.xacro',
        ]
    )
    rvizconfig_file = PathJoinSubstitution(
        [FindPackageShare('example_table_description'), 'rviz', 'table_example.rviz']
    )

    robot_description = ParameterValue(
        Command(['xacro ', description_file]),
        value_type=str,
    )

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{'robot_description': robot_description}],
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', rvizconfig_file],
        ),
    ])
