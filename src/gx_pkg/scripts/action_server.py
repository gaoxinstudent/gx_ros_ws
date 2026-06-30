#!/usr/bin/env python3
"""
action_server.py - ROS2 动作服务端节点
实现 /gx_move 动作，模拟机器人移动到目标位置并反馈进度
"""
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from gx_pkg.action import GxMove
import math
import time


class GxActionServer(Node):
    def __init__(self):
        super().__init__('gx_action_server')
        self._action_server = ActionServer(
            self,
            GxMove,
            'gx_move',
            self.execute_callback
        )
        self.get_logger().info('GxActionServer 节点已启动，等待动作目标...')

    async def execute_callback(self, goal_handle):
        self.get_logger().info(
            f'[动作目标] 移动到 ({goal_handle.request.target_x}, '
            f'{goal_handle.request.target_y})'
        )

        feedback_msg = GxMove.Feedback()
        result = GxMove.Result()

        # 起始位置
        current_x = 0.0
        current_y = 0.0
        target_x = goal_handle.request.target_x
        target_y = goal_handle.request.target_y

        # 计算总距离
        total_distance = math.sqrt(target_x**2 + target_y**2)
        steps = 10

        for i in range(1, steps + 1):
            # 模拟运动：每次移动 1/10 的距离
            current_x = target_x * (i / steps)
            current_y = target_y * (i / steps)

            feedback_msg.current_x = current_x
            feedback_msg.current_y = current_y
            feedback_msg.progress_percent = (i / steps) * 100.0

            self.get_logger().info(
                f'  [反馈] 进度: {feedback_msg.progress_percent:.0f}% '
                f'位置: ({current_x:.2f}, {current_y:.2f})'
            )

            goal_handle.publish_feedback(feedback_msg)
            time.sleep(0.5)

        goal_handle.succeed()

        result.final_x = current_x
        result.final_y = current_y
        result.distance_traveled = total_distance

        self.get_logger().info(
            f'[动作完成] 最终位置: ({result.final_x:.2f}, '
            f'{result.final_y:.2f}), 移动距离: {result.distance_traveled:.2f}'
        )
        return result


def main(args=None):
    rclpy.init(args=args)
    node = GxActionServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.get_logger().info('GxActionServer 节点已停止')
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
