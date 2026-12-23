# TA-Quadcopter-v12-ArUco-Marker
Quadcopter v12: Kaji Simulasi ROS2 dan Implementasi Uji Terbang Precision Landing

## Dokumen

| File | Isi |
|---|---|
| [docs/01-catatan-bimbingan.md](docs/01-catatan-bimbingan.md) | Arahan pembimbing, keputusan tim, pertanyaan yang belum dijawab |
| [docs/02-materi-ta.md](docs/02-materi-ta.md) | Ruang lingkup, arsitektur, skenario uji, hasil sementara, batasan |
| [docs/03-tutorial-yang-dijalankan.md](docs/03-tutorial-yang-dijalankan.md) | Langkah pemasangan dan percobaan yang sudah dijalankan, lengkap dengan bukti |
| [docs/04-versi-software.md](docs/04-versi-software.md) | Versi software dan parameter kamera yang dipakai |
| [docs/05-referensi-jurnal.md](docs/05-referensi-jurnal.md) | Daftar jurnal yang dipakai, tautan, dan catatan bacaan |
| [docs/06-catatan-bimbingan-minggu-7.md](docs/06-catatan-bimbingan-minggu-7.md) | Catatan bimbingan minggu ke-7: konsep sistem dan arahan proposal |
| [referensi/](referensi/) | Satu catatan per jurnal (format Obsidian), mulai dari `Daftar jurnal simulasi TA-3 Fitri.md` |

## Skrip

Bagian simulasi (PX4 SITL + Gazebo + ROS 2 + deteksi ArUco). Semua skrip hanya untuk SITL.

| File | Fungsi |
|---|---|
| `scripts/px4_arm_takeoff_land.py` | Arm, take-off, tahan 5 detik, land lewat MAVLink (pymavlink) |
| `scripts/px4_naik_tahan_lama.py` | Sama seperti di atas, tahan 60 detik (untuk perekaman deteksi saat hover) |
| `scripts/px4_offboard_maju_4m.py` | Take-off, mode Offboard, maju 4 m, hover 3 detik, land |
| `scripts/3_kamera_px4.sh` | Jembatan kamera Gazebo ke ROS 2 (`/camera/image`, `/camera/camera_info`) |
| `scripts/4_marker_px4.sh` | Pasang marker ArUco ID 26 ke dunia Gazebo yang sedang jalan |

## Lingkungan yang dipakai

Ubuntu 26.04.1, ROS 2 Lyrical, Gazebo Sim 10.5.0, PX4 v1.17.0 (SITL, model `gz_x500_mono_cam_down`), QGroundControl v5.1.5, Python 3.14.4, OpenCV 5.1.0.
PX4 belum mendukung Ubuntu 26.04 secara resmi. Di laptop ini build dan SITL berjalan, tanpa jaminan resmi.

## Cara menjalankan ulang

Satu tab terminal untuk satu proses. Skrip PX4 disalin ke `~/ta_px4`. Marker dan detektor (`aruco_node.py`) ada di `~/ta_sim`.

1. SITL: `source ~/venv-px4/bin/activate`, `cd ~/PX4-Autopilot`, `make px4_sitl gz_x500_mono_cam_down`
2. Kamera: `bash ~/ta_px4/3_kamera_px4.sh`
3. Detektor: `source /opt/ros/lyrical/setup.bash && /usr/bin/python3 ~/ta_sim/aruco_node.py --size 0.30 --csv deteksi_hover_<n>.csv`
4. QGroundControl: `~/Downloads/QGroundControl-x86_64.AppImage`. Tunggu `Ready for takeoff!` di tab SITL.
5. Terbang: `source ~/venv-px4/bin/activate && python3 ~/ta_px4/px4_naik_tahan_lama.py`
6. Marker, sekali saja per sesi SITL: `bash ~/ta_px4/4_marker_px4.sh [x] [y]`
7. Selesai: Ctrl+C di tab detektor, lalu di tab SITL, kamera, dan QGC.

Catatan: buka QGC sebelum menjalankan skrip terbang, karena `Ready for takeoff!` baru muncul setelah QGC tersambung.

## Hasil sejauh ini (SITL, baru satu kali per uji)

- arm, take-off, land lewat MAVLink: tiga ACK diterima, naik 2,51 m, mendarat dan disarm
- mode Offboard: maju 3,95 m dari target 4,0 m, simpangan samping 0,15 m
- deteksi ArUco ID 26 dari kamera drone saat hover: 321 deteksi, jarak 0,19 sampai 2,65 m

Belum diuji: pengulangan, ketinggian 1 m dan 3 m, marker di titik lain, dua marker, perbandingan pose dengan Gazebo.
