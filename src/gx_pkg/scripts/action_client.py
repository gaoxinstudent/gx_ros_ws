#!/usr/bin/env python3
"""
action_client.py - ROS2 动作客户端节点
调用 /gx_move 动作，发送目标位置并接收反馈和结果
"""
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from gx_pkg.action import GxMove


class GxActionClient(Node):
    def __init__(self):
        super().__init__('gx_action_client')
        self._action_client = ActionClient(self, GxMove, 'gx_move')
        self.get_logger().info('GxActionClient 节点已启动')

    def send_goal(self, target_x, target_y):
        goal_msg = GxMove.Goal()
        goal_msg.target_x = target_x
        goal_msg.target_y = target_y

        self.get_logger().info(
            f'[发送目标] 移动到 ({target_x}, {target_y})'
        )

        self._action_client.wait_for_server()
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        )
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().warn('目标被拒绝')
            return

        self.get_logger().info('目标被接受，等待结果...')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        self.get_logger().info(
            f'[动作最终结果] 最终位置: ({result.final_x:.2f}, '
            f'{result.final_y:.2f}), '
            f'移动距离: {result.distance_traveled:.2f}'
        )
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(
            f'[反馈] 进度: {feedback.progress_percent:.0f}% '
            f'当前位置: ({feedback.current_x:.2f}, {feedback.current_y:.2f})'
        )


def main(args=None):
    rclpy.init(args=args)
    node = GxActionClient()
    node.send_goal(10.0, 5.0)
    rclpy.spin(node)


if __name__ == '__main__':
    main()
