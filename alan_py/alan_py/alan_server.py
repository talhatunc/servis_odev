#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class AlanSunucusu(Node):
    def __init__(self):
        super().__init__('alan_server')
        self.srv = self.create_service(
            RectangleArea,
            'rectangle_area',
            self.alan_hesapla_callback
        )
        self.get_logger().info('RectangleArea servis hazır')

    def alan_hesapla_callback(self, request, response):
        if request.width <= 0.0 or request.height <= 0.0:
            response.area = 0.0
            response.success = False
            self.get_logger().warn(
                f'HATA: geçersiz değr {request.width}, {request.height}'
            )
            return response

        response.area = float(request.width * request.height)
        response.success = True
        self.get_logger().info(
            f'width={request.width}, height={request.height} -> area={response.area}'
        )
        return response


def main(args=None):
    rclpy.init(args=args)
    node = AlanSunucusu()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
