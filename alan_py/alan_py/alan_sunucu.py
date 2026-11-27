import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class AlanSunucu(Node):
    def __init__(self):
        super().__init__('alan_sunucu_dugumu')
        self.servis = self.create_service(
            RectangleArea, 'rectangle_area', self.alan_hesapla_callback
        )
        self.get_logger().info('RectangleArea servisi hazir, istek bekleniyor...')

    def alan_hesapla_callback(self, request, response):
        genislik = request.width
        yukseklik = request.height

        if genislik < 0.0 or yukseklik < 0.0:
            response.area = 0.0
            response.success = False
            self.get_logger().warn(
                f'Gecersiz istek (negatif deger): width={genislik}, height={yukseklik}'
            )
        else:
            response.area = genislik * yukseklik
            response.success = True
            self.get_logger().info(
                f'Hesaplandi: {genislik} x {yukseklik} = {response.area}'
            )
        return response


def main(args=None):
    rclpy.init(args=args)
    dugum = AlanSunucu()
    rclpy.spin(dugum)
    rclpy.shutdown()


if __name__ == '__main__':
    main()
