import sys
import rclpy
from rclpy.node import Node
from alan_interfaces.srv import RectangleArea


class AlanIstemci(Node):
    def __init__(self):
        super().__init__('alan_istemci_dugumu')
        self.istemci = self.create_client(RectangleArea, 'rectangle_area')
        while not self.istemci.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servis aktif degil, bekleniyor...')
        self.istek = RectangleArea.Request()

    def istek_gonder(self, genislik, yukseklik):
        self.istek.width = float(genislik)
        self.istek.height = float(yukseklik)
        return self.istemci.call_async(self.istek)


def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) < 3:
        print('Kullanim: ros2 run alan_py istemci <width> <height>')
        return

    dugum = AlanIstemci()
    gelecek_yanit = dugum.istek_gonder(sys.argv[1], sys.argv[2])
    rclpy.spin_until_future_complete(dugum, gelecek_yanit)

    sonuc = gelecek_yanit.result()
    if sonuc.success:
        dugum.get_logger().info(f'Basarili! Dikdortgen Alani: {sonuc.area}')
    else:
        dugum.get_logger().error('Hata: Genislik veya yukseklik negatif olamaz!')

    dugum.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
