#!/usr/bin/env python3
import sys
import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class AlanIstemcisi(Node):
    def __init__(self):
        super().__init__('alan_client')
        self.client = self.create_client(RectangleArea, 'rectangle_area')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('bekleniyor')

    def istek_gonder(self, width: float, height: float):
        req = RectangleArea.Request()
        req.width = width
        req.height = height
        return self.client.call_async(req)


def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        rclpy.shutdown()
        return

    try:
        width = float(sys.argv[1])
        height = float(sys.argv[2])
    except ValueError:
        print('HATA: width heigt sayı olmalıdır!')
        rclpy.shutdown()
        return

    node = AlanIstemcisi()
    future = node.istek_gonder(width, height)
    rclpy.spin_until_future_complete(node, future)

    if future.result() is not None:
        res = future.result()
        node.get_logger().info(f'Sonuç -> success: {res.success}, area: {res.area}')
    else:
        node.get_logger().error('HATA: Bir hata meydana geldi!')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
