---
judul: Tutorial yang sudah dijalankan
diperbarui: 2026-12-12
status: draf
---

# Tutorial yang sudah dijalankan

Urutan pemasangan dan percobaan PX4 SITL di laptop simulasi, dari persiapan sampai deteksi marker. Setiap tahap punya bukti (keluaran terminal atau foto layar). Versi lengkapnya ada di [04-versi-software.md](04-versi-software.md).

## Aturan kerja

- Satu tab terminal untuk satu proses panjang: SITL, QGroundControl, dan tiap bridge masing-masing satu tab.
- Tab untuk SITL harus berawalan `(venv-px4)`: `source ~/venv-px4/bin/activate`. Tab untuk `gz` dan `ros2` tidak perlu.
- Jalankan hanya satu SITL. Menjalankan `make px4_sitl ...` saat SITL masih hidup gagal dengan `PX4 server already running for instance 0`. Menutup jendela Gazebo tidak menghentikan SITL. Berhenti dengan Ctrl+C di tab `make`.
- Buka QGC sebelum skrip terbang. `Ready for takeoff!` baru muncul setelah QGC tersambung.
- Tempel perintah satu per satu. Skrip dari chat disimpan lewat editor teks, bukan ditempel ke terminal.
- Jangan jalankan `apt autoremove`, dan jangan ubah file asli PX4.

## Tahap A: Persiapan

1. Cadangkan folder kerja lama: `cp -a ~/ta_sim ~/ta_sim_cadangan_2026-12-02` (jalankan sekali saja).
2. Unduh `QGroundControl-x86_64.AppImage` dari halaman rilis resmi QGC, lalu `chmod +x` dan jalankan.

Bukti: menu QGC menampilkan `QGroundControl Version v5.1.5 64 bit`.

## Tahap B: Unduh source PX4

```bash
cd ~
git clone https://github.com/PX4/PX4-Autopilot.git --recursive
cd ~/PX4-Autopilot
git checkout v1.17.0
git submodule sync --recursive && git submodule update --init --recursive
git describe --tags
```

Bukti: `git describe --tags` menampilkan `v1.17.0`, `git status --short` tanpa baris `M`. Unduhan submodule bisa terlihat diam beberapa menit (terutama `jMAVSim`), tunggu sampai selesai.

## Tahap C: Tinjau skrip pemasangan sebelum dijalankan

Baca `Tools/setup/ubuntu.sh` dulu. Dengan `--no-nuttx --no-sim-tools`, skrip hanya menjalankan `apt install` 25 paket umum dan `pip install -r requirements.txt`. Tanpa `--no-sim-tools`, skrip memasang Gazebo Harmonic dan repo OSRF yang bisa bentrok dengan Gazebo Sim 10.5.0.

## Tahap D: Pasang dependensi di virtual environment

```bash
python3 -m venv ~/venv-px4
source ~/venv-px4/bin/activate
cd ~/PX4-Autopilot
bash Tools/setup/ubuntu.sh --no-nuttx --no-sim-tools
```

Bukti: kode keluar 0, `ninja --version` menampilkan 1.13.2, `gz sim --version` tetap 10.5.0, `gz-harmonic` tidak terpasang. Pesan `pip` tentang `launch-ros` dan `osrf_pycommon` muncul tapi tidak menghentikan skrip.

## Tahap E: Bangun dan jalankan SITL

```bash
source ~/venv-px4/bin/activate
cd ~/PX4-Autopilot
make px4_sitl gz_x500
```

Di tab lain jalankan QGC. Untuk take-off dari QGC: tekan Takeoff di bilah kiri, lalu **tekan dan tahan** tombol konfirmasi di tengah atas.

Bukti: log SITL mencetak `Gazebo simulator 10.5.0` dan `Ready for takeoff!`. Drone naik ke sekitar 3 m (QGC 3,0 m, Gazebo Z 2,9176 m) lalu mendarat (Z -0,0130 m).

## Tahap F: Model berkamera dan gambar ke ROS 2

```bash
make px4_sitl gz_x500_mono_cam_down        # tab SITL (venv-px4)
bash scripts/3_kamera_px4.sh               # tab jembatan kamera
ros2 topic hz /camera/image                # cek laju
```

Skrip `3_kamera_px4.sh` mencari topik `.../sensor/imager/image` dan meneruskannya ke `/camera/image` dan `/camera/camera_info`.

Bukti: gambar sekitar 30 Hz, `camera_info` 1280 x 960 tanpa distorsi, `fx = fy = 539,936`.

## Tahap G: Program mengendalikan drone lewat MAVLink

| Langkah | Skrip | Hasil |
|---|---|---|
| 7a | satu perintah `pymavlink` ke `udpin:0.0.0.0:14540` | heartbeat PX4 diterima (`type` 2, `autopilot` 12) |
| 7b | baca telemetri 8 detik | `LOCAL_POSITION_NED` sekitar 30 Hz, `ATTITUDE` sekitar 100 Hz |
| 7c | [`scripts/px4_arm_takeoff_land.py`](../scripts/px4_arm_takeoff_land.py) | tiga ACK diterima, naik 2,51 m, mendarat dan disarm |
| 7d | [`scripts/px4_offboard_maju_4m.py`](../scripts/px4_offboard_maju_4m.py) | masuk Offboard, maju 3,95 m dari 4,0 m, simpangan samping 0,15 m, land diterima |

Cara menjalankan 7c atau 7d: satu SITL hidup, QGC sudah Ready, lalu di tab `(venv-px4)`:

```bash
python3 scripts/px4_arm_takeoff_land.py
python3 scripts/px4_offboard_maju_4m.py
```

Rem darurat: Ctrl+C di tab skrip (skrip memanggil land), atau tombol Land di QGC. Kedua skrip hanya untuk SITL dan tidak mengubah parameter PX4.

Catatan teknis mode: `custom_mode = main_mode x 65536 + sub_mode x 16777216`. Offboard adalah main mode 6, jadi `custom_mode` 393216. Hold adalah main 4 sub 3, jadi 50593792.

## Tahap H dan I: Marker ID 26 dan deteksi dari kamera drone

Dunia bawaan PX4 (`aruco.sdf`) memakai marker ID 0, jadi tidak dipakai. Marker ID 26 (`aruco_26`, hitam 0,30 m, total 0,40 m) dan detektor `aruco_node.py` dipakai ulang dari folder kerja lama. Keduanya tidak bergantung pada ArduPilot.

Urutan, satu tab per baris:

1. SITL: `make px4_sitl gz_x500_mono_cam_down` (tab `venv-px4`, dari `~/PX4-Autopilot`)
2. Kamera: `bash scripts/3_kamera_px4.sh`
3. Detektor: `source /opt/ros/lyrical/setup.bash && /usr/bin/python3 ~/ta_sim/aruco_node.py --size 0.30 --csv deteksi_hover_<n>.csv`
4. QGC: jalankan AppImage, tunggu `Ready for takeoff!`
5. Terbang: `python3 scripts/px4_naik_tahan_lama.py` (naik, hover 60 detik, mendarat)
6. Marker, **sekali saja per sesi SITL**: `bash scripts/4_marker_px4.sh [x] [y]`
7. Selesai: Ctrl+C di tab detektor (CSV tertutup), lalu tab SITL, kamera, dan QGC.

Hasil satu penerbangan: 321 deteksi ID 26, jarak kamera ke marker 0,19 sampai 2,65 m, 295 deteksi di atas 2 m. Kolom CSV: `t_ros_s,id,x_m,y_m,z_m,yaw_deg,u_px,v_px,sisi_px`.

## Masalah yang pernah muncul

| Masalah | Penyebab / penanganan |
|---|---|
| `PX4 server already running for instance 0` | SITL masih hidup. Ctrl+C di tab `make`, cek `pgrep -fa build/px4_sitl_default/bin/px4` kosong |
| `Preflight Fail: No connection to the GCS` terus berulang | QGC belum dibuka. Buka QGC dulu |
| Gazebo crash | Marker dihapus dan dipasang berulang. Pasang sekali per sesi SITL |
| `python3` di tab biasa menunjuk ke venv lama | Aktifkan `venv-px4` di tab SITL, gunakan `/usr/bin/python3` untuk detektor ROS 2 |
| Kamera Gazebo kehilangan drone setelah klik di tampilan 3D | Klik memilih `ground_plane`. Jangan klik tampilan 3D, baca ketinggian dari angka |
| Laju kamera turun saat detektor berjalan | Dugaan beban CPU, belum diukur |
| Skrip yang ditempel ke terminal bash | Simpan lewat editor teks, bukan ditempel ke terminal |
