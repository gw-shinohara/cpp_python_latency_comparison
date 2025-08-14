from launch import LaunchDescription
from launch_ros.actions import ComposableNodeContainer
from launch_ros.descriptions import ComposableNode

def generate_launch_description():
    """コンポーザブルノードをコンテナにロードして起動する."""

    # コンポーネントをホストするコンテナプロセスを定義
    container = ComposableNodeContainer(
            name='image_container',
            namespace='',
            package='rclcpp_components',
            executable='component_container',
            composable_node_descriptions=[
                # Publisherコンポーネントの定義
                ComposableNode(
                    package='cpp_python_latency_comparison',
                    plugin='cpp_latency::ImagePublisher',
                    name='image_publisher'),

                # Subscriberコンポーネントの定義
                ComposableNode(
                    package='cpp_python_latency_comparison',
                    plugin='cpp_latency::ImageSubscriber',
                    name='image_subscriber'),
            ],
            output='screen',
    )

    return LaunchDescription([container])
