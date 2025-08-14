#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from sensor_msgs.msg import Image
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSHistoryPolicy

# ★ 1. 作成したカスタムメッセージをインポート
from cpp_python_latency_comparison.msg import Latency

class ImageSubscriber(Node):
    def __init__(self):
        super().__init__('image_subscriber_py')

        qos_profile = QoSProfile(
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=1
        )

        self.subscription = self.create_subscription(
            Image,
            'image_topic',
            self.listener_callback,
            qos_profile)

        # ★ 2. レイテンシ配信用に新しいPublisherを作成
        self.latency_publisher = self.create_publisher(Latency, '/latency_data', 10)

    def listener_callback(self, msg):
        now = self.get_clock().now()
        stamp = Time.from_msg(msg.header.stamp)
        latency = now - stamp

        # ★ 3. 新しいメッセージを作成してレイテンシを格納
        latency_msg = Latency()
        latency_msg.latency_ms = float(latency.nanoseconds / 1e6)
        latency_msg.measurement_stamp = now.to_msg()

        # ★ 4. メッセージをパブリッシュ
        self.latency_publisher.publish(latency_msg)

        # 元のログ出力は不要であればコメントアウト
        # self.get_logger().info(f'Python Latency: {latency_msg.latency_ms:.3f} ms')

def main(args=None):
    rclpy.init(args=args)
    node = ImageSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
