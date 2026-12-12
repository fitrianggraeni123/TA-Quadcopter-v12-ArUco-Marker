#!/usr/bin/env bash
# Pasang marker ArUco ID 26 (kotak hitam 0,30 m, bingkai putih sampai 0,40 m)
# di dunia Gazebo PX4 yang sedang berjalan.
# Pemakaian: bash ~/ta_px4/4_marker_px4.sh [x] [y]
#   x dan y dalam meter, sumbu DUNIA GAZEBO (bukan sumbu NED PX4). Default x=0 y=0.
# Jalankan SEKALI saja per sesi SITL. Jangan hapus-pasang berulang
# (catatan lama: Gazebo sempat crash saat marker dihapus dan dipasang berulang).
# Tidak memakai env.sh lama (itu untuk ArduPilot).

# Sama dengan yang dipakai PX4 untuk Gazebo
export GZ_IP=127.0.0.1

TA_SIM_DIR=${TA_SIM_DIR:-$HOME/ta_sim}
X=${1:-0}
Y=${2:-0}
SDF="$TA_SIM_DIR/models/aruco_26/model.sdf"
[ -f "$SDF" ] || { echo "Model tidak ditemukan: $SDF"; exit 1; }

SRV=$(gz service -l | grep -E '/world/[^/]+/create$' | head -n 1)
[ -n "$SRV" ] || { echo "Layanan /world/<nama>/create tidak ditemukan. Gazebo sudah jalan?"; exit 1; }
echo "[marker] Memakai layanan: $SRV"
echo "[marker] Posisi: x=$X y=$Y z=0.01 (meter, sumbu dunia Gazebo)"

gz service -s "$SRV" --reqtype gz.msgs.EntityFactory --reptype gz.msgs.Boolean --timeout 5000 \
  --req "sdf_filename: \"$SDF\", name: \"aruco_26\", pose: {position: {x: $X, y: $Y, z: 0.01}}"
