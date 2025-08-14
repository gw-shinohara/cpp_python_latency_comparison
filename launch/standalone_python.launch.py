from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    """独立したプロセスとしてPythonノードをそれぞれ起動する."""

    return LaunchDescription([
        # PublisherのPythonスクリプトを起動
        Node(
            package='cpp_python_latency_comparison',
            executable='image_publisher.py',
            name='image_publisher_py',
            output='screen'
        ),

        # SubscriberのPythonスクリプトを起動
        Node(
            package='cpp_python_latency_comparison',
            executable='image_subscriber.py',
            name='image_subscriber_py',
            output='screen'
        ),
    ])
