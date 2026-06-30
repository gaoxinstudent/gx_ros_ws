#!/usr/bin/env python3
"""
service_client.py - ROS2 客户端节点
调用 /gx_calculate 服务，发送两个整数并接收计算结果
"""
import sys
import rclpy
from rclpy.node import Node
from gx_pkg.srv import GxCalculate


class GxServiceClient(Node):
    def __init__(self):
        super().__init__('gx_service_client')
        self.client = self.create_client(GxCalculate, 'gx_calculate')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().warn('等待 gx_calculate 服务...')
        self.get_logger().info('已连接到 gx_calculate 服务')

    def send_request(self, a, b):
        request = GxCalculate.Request()
        request.a = a
        request.b = b
        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        if future.result() is not None:
            response = future.result()
            self.get_logger().info(
                f'[服务结果] {request.a} + {request.b} = {response.sum} '
                f'({response.operation})'
            )
            return response
        else:
            self.get_logger().error('服务调用失败')
            return None


def main(args=None):
    rclpy.init(args=args)
    node = GxServiceClient()
    # 发送几组测试数据
    test_cases = [(10, 20), (100, 200), (-5, 15)]
    for a, b in test_cases:
        node.send_request(a, b)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
