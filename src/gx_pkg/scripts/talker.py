#!/usr/bin/env python3
"""
talker.py - ROS2 发布者节点
发布 GxInfo 自定义消息到 /gx_info 话题
"""
import rclpy
from rclpy.node import Node
from gx_pkg.msg import GxInfo
import time


class GxTalker(Node):
    def __init__(self):
        super().__init__('gx_talker')
        self.publisher_ = self.create_publisher(GxInfo, 'gx_info', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.count = 0
        self.get_logger().info('GxTalker 节点已启动，正在发布消息到 /gx_info ...')

    def timer_callback(self):
        msg = GxInfo()
        msg.device_name = f'GX_Sensor_{self.count:03d}'
        msg.sensor_value = float(self.count * 1.5)
        msg.timestamp = time.time()

        self.publisher_.publish(msg)
        self.get_logger().info(
            f'[发布] device: {msg.device_name}, '
            f'value: {msg.sensor_value:.2f}, '
            f'time: {msg.timestamp:.2f}'
        )
        self.count += 1


def main(args=None):
    rclpy.init(args=args)
    node = GxTalker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('GxTalker 节点已停止')
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
