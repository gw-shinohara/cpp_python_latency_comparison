#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
import numpy as np

class ImagePublisher(Node):
    def __init__(self):
        super().__init__('image_publisher_py')
        self.publisher_ = self.create_publisher(Image, 'image_topic', 10)
        self.timer = self.create_timer(0.1, self.timer_callback) # 100ms
        # 約1MBのダミーデータ
        self.dummy_data = np.random.randint(0, 255, size=(768, 1024, 3), dtype=np.uint8).tobytes()

    def timer_callback(self):
        msg = Image()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.data = self.dummy_data
        self.publisher_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = ImagePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()


