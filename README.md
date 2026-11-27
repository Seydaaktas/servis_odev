# ROS 2 RectangleArea Servisi Odevi

## Paket Yapisi
* **alan_interfaces**: RectangleArea.srv (width, height -> area, success)
* **alan_py**: sunucu ve istemci dugumleri (negatif degerler success: False ile reddedilir)

## Derleme ve Calistirma
```bash
cd ~/ros2_ws && colcon build --packages-select alan_interfaces alan_py
source install/setup.bash
ros2 run alan_py sunucu
ros2 run alan_py istemci 5.0 4.0
ros2 run alan_py istemci -3.0 4.0
```

## ros2 service call Ciktisi
```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 6.5, height: 2.0}"
```
```text
waiting for service to become available...
requester: making request: alan_interfaces.srv.RectangleArea_Request(width=6.5, height=2.0)

response:
alan_interfaces.srv.RectangleArea_Response(area=13.0, success=True)
```
