from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    """独立したプロセスとしてC++ノードをそれぞれ起動する."""

    return LaunchDescription([
        # Publisherの実行ファイルを起動
        Node(
            package='cpp_python_latency_comparison',
            executable='publisher_standalone',
            name='publisher_standalone_cpp',
            output='screen'
        ),

        # Subscriberの実行ファイルを起動
        Node(
            package='cpp_python_latency_comparison',
            executable='subscriber_standalone',
            name='subscriber_standalone_cpp',
            output='screen'
        ),
    ])
