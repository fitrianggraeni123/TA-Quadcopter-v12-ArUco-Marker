---
judul: Catatan versi software
diperbarui: 2026-12-12
status: draf
---

# Catatan versi software

Semua angka di bawah berasal dari laptop simulasi. Kolom **Bukti** menunjukkan apakah angka itu terbaca langsung dari terminal atau layar, atau hanya dari dokumentasi atau hitungan.

## Laptop dan sistem

| Komponen | Versi / nilai | Bukti |
|---|---|---|
| Perangkat | Acer Aspire AL14-71P | terbaca di terminal |
| Sistem operasi | Ubuntu 26.04.1 LTS (`resolute`) | terminal |
| Kernel | 7.0.0-44-generic | terminal |
| RAM, swap | 14 GiB, 4,0 GiB | terminal |
| Disk | 196 GB, sekitar 159 GB kosong sebelum PX4 dipasang | terminal |
| GPU | Intel Iris Xe (terintegrasi), tanpa GPU terpisah | terminal |

## Perangkat lunak simulasi

| Komponen | Versi | Bukti | Catatan |
|---|---|---|---|
| ROS 2 | Lyrical | terminal | |
| Gazebo Sim | 10.5.0 | terminal | Dari paket vendor ROS di `/opt/ros/lyrical/opt/gz_*_vendor`, bukan repo Gazebo/OSRF. Tetap 10.5.0 setelah PX4 dipasang |
| ros_gz | 3.0.10 | terminal | `parameter_bridge` dipakai untuk kamera |
| ros-lyrical-gz-sim-vendor | 0.4.6 | terminal | |
| PX4-Autopilot | v1.17.0 (commit `d6f12ad1c4`) | terminal | SITL terbangun dan jalan |
| Model PX4 | `gz_x500` dan `gz_x500_mono_cam_down` | terminal | Model kedua memakai `SYS_AUTOSTART=4014` |
| QGroundControl | v5.1.5 (AppImage) | layar aplikasi | Checksum file belum dicek |
| Python | 3.14.4 | terminal | |
| OpenCV | 5.1.0 | terminal | Catatan awal (23 Nov) menulis 4.10.0, penyebab perbedaan belum diketahui |
| `cv2.aruco` | tersedia | tidak langsung | Detektor `DICT_4X4_50` menghasilkan 321 deteksi dengan OpenCV 5.1.0 |
| `ninja-build` | 1.13.2 | terminal | |
| git | 2.53.0 | terminal | |

## Lingkungan Python PX4 (`~/venv-px4`)

Paket dipasang oleh `Tools/setup/ubuntu.sh --no-nuttx --no-sim-tools` di dalam virtual environment, bukan ke Python sistem.

| Paket | Versi |
|---|---|
| empy | 3.3.4 (Python sistem tetap 4.2.1) |
| numpy | 2.5.5 |
| pandas | 3.1.2 |
| matplotlib | 3.11.2 |
| pymavlink | 2.4.50 |
| jinja2 | 3.1.6 |
| lxml | 6.2.1 |
| pyyaml | 6.0.4 |
| nunavut | 3.1.1 |
| pyros-genmsg | 0.5.8 |
| pyulog | 1.4.0 |
| sympy | 1.14.0 |

## Parameter kamera simulasi (`x500_mono_cam_down`)

| Parameter | Nilai | Bukti |
|---|---|---|
| Resolusi | 1280 x 960 | `camera_info` |
| `fx`, `fy` | 539,936 | `camera_info` |
| `cx`, `cy` | 640, 480 | `camera_info` |
| Distorsi | tanpa distorsi (`plumb_bob`, semua nol) | `camera_info` |
| FOV horizontal | sekitar 99,7 derajat | hitungan dari `camera_info` |
| Laju gambar | sekitar 30 Hz saat drone diam | terminal. Turun ke 8 sampai 22 Hz saat detektor berjalan |
| `frame_id` | `camera_link` (bukan optical frame) | `camera_info` |

## Marker

| Item | Nilai |
|---|---|
| Dictionary | `DICT_4X4_50` |
| ID | 26 |
| Ukuran | kotak hitam 0,30 m, total dengan bingkai putih 0,40 m |

## Jalur MAVLink

| Item | Nilai |
|---|---|
| Alamat program | `udpin:0.0.0.0:14540` (port onboard PX4 SITL) |
| Sistem dan komponen target | 1 dan 1 |

## Catatan kompatibilitas

- Dokumentasi PX4 menyebut Ubuntu 24.04 dan 22.04 sebagai OS yang didukung. Ubuntu 26.04 belum didukung resmi. Di laptop ini build dan SITL tetap berjalan, jadi hasilnya tanpa jaminan resmi.
- Skrip `ubuntu.sh` dijalankan dengan `--no-nuttx --no-sim-tools` supaya tidak memasang Gazebo Harmonic dan tidak mengganggu Gazebo Sim 10.5.0 yang sudah ada.
- Jalur ROS 2 lewat uXRCE-DDS tidak dipakai. Tabel dokumentasi PX4 mencantumkan Agent 3.0.2 untuk Lyrical di sisi PX4 v1.18, yang masih beta saat dicatat.
- `python3` di tab terminal biasa menunjuk ke virtual environment lama. Tab untuk SITL harus berawalan `(venv-px4)`.

## Belum diketahui

- Versi JetPack, ROS 2, Python, dan OpenCV di Jetson drone.
- Versi firmware PX4 yang akan dipasang di Pixhawk 6C. Versi SITL harus sama dengan firmware di drone.
- Resolusi, FOV, dan arah pasang kamera drone asli.
- Versi akhir `git`, `rsync`, dan `zip` setelah skrip pemasangan.
