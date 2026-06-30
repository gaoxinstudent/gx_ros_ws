#!/usr/bin/env python3
"""
listener.py - ROS2 订阅者节点
订阅 /gx_info 话题，接收 GxInfo 消息
"""
import rclpy
from rclpy.node import Node
from gx_pkg.msg import GxInfo


class GxListener(Node):
    def __init__(self):
        super().__init__('gx_listener')
        self.subscription = self.create_subscription(
            GxInfo,
            'gx_info',
            self.listener_callback,
            10
        )
        self.get_logger().info('GxListener 节点已启动，等待 /gx_info 消息...')

    def listener_callback(self, msg):
        self.get_logger().info(
            f'[接收] device: {msg.device_name}, '
            f'value: {msg.sensor_value:.2f}, '
            f'time: {msg.timestamp:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = GxListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('GxListener 节点已停止')
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
