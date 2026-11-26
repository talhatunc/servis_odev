# RectangleArea Servisi

ROS 2 ile dikdortgen alanını hesaplayan `alan_interfaces` ve `alan_py` paketleri. Negatif veya sıfır değerlerde `success=False` döndürüyor.

## Derleme
```bash
cd ~/ros2_ws
colcon build --packages-select alan_interfaces alan_py
source install/setup.bash	

## Ekran Görüntüsü
![Çalışma Ekran Görüntüsü](Screenshot.png)
