#!/usr/bin/env bash
# Jembatan kamera PX4 (drone x500_mono_cam_down) dari Gazebo ke ROS 2.
# Hasil di ROS 2: /camera/image dan /camera/camera_info
# Jalankan SETELAH SITL jalan: bash ~/ta_px4/3_kamera_px4.sh
# Tidak memakai env.sh lama (itu untuk ArduPilot).

ROS_SETUP=/opt/ros/${ROS_DISTRO_NAME:-lyrical}/setup.bash
if [ -f "$ROS_SETUP" ]; then
  source "$ROS_SETUP"
else
  echo "[kamera] $ROS_SETUP tidak ada. Cek nama distro ROS 2."
  exit 1
fi

# Sama dengan yang dipakai PX4 untuk Gazebo
export GZ_IP=127.0.0.1

TOPIC=$(gz topic -l | grep -E '/sensor/imager/image$' | head -n 1)
if [ -z "$TOPIC" ]; then
  echo "[kamera] Topik kamera tidak ditemukan. Pastikan SITL x500_mono_cam_down sudah jalan."
  echo "[kamera] Topik yang memuat 'image':"
  gz topic -l | grep -i image
  exit 1
fi
CINFO="${TOPIC%/image}/camera_info"
echo "[kamera] Topik gambar      : $TOPIC"
echo "[kamera] Topik camera_info : $CINFO"

echo "[kamera] Menjalankan jembatan ros_gz (biarkan terbuka)..."
exec ros2 run ros_gz_bridge parameter_bridge \
  "$TOPIC@sensor_msgs/msg/Image[gz.msgs.Image" \
  "$CINFO@sensor_msgs/msg/CameraInfo[gz.msgs.CameraInfo" \
  --ros-args -r "$TOPIC:=/camera/image" -r "$CINFO:=/camera/camera_info"
