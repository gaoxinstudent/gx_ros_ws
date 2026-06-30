#!/usr/bin/env python3
"""
service_server.py - ROS2 服务端节点
提供 /gx_calculate 服务，接收两个整数并返回它们的和
"""
import rclpy
from rclpy.node import Node
from gx_pkg.srv import GxCalculate


class GxServiceServer(Node):
    def __init__(self):
        super().__init__('gx_service_server')
        self.srv = self.create_service(GxCalculate, 'gx_calculate', self.callback)
        self.get_logger().info('GxServiceServer 节点已启动，等待服务请求...')

    def callback(self, request, response):
        response.sum = request.a + request.b
        response.operation = f'{request.a} + {request.b} = {response.sum}'
        self.get_logger().info(
            f'[服务响应] {request.a} + {request.b} = {response.sum}'
        )
        return response


def main(args=None):
    rclpy.init(args=args)
    node = GxServiceServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('GxServiceServer 节点已停止')
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
