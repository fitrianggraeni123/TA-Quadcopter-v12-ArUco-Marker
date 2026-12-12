---
judul: Materi TA
diperbarui: 2026-12-12
status: draf
---

# Materi TA: Simulasi ROS 2 ArUco Marker

Bagian dari proyek Quadcopter v12: Kaji Simulasi ROS 2 dan Implementasi Uji Terbang Precision Landing.

## Ruang lingkup

Simulasi deteksi dan estimasi pose ArUco marker memakai PX4 SITL, Gazebo, dan ROS 2. Tidak ada uji terbang nyata di bagian ini. Uji terbang dikerjakan di TA lain dalam tim yang sama, jadi hasil simulasi harus bisa diserahkan dan dijalankan ulang oleh tim itu.

## Tujuan

1. Menyediakan lingkungan simulasi PX4 SITL dengan kamera yang bisa dipakai tim penerbangan.
2. Membuktikan bahwa marker ArUco terdeteksi dari kamera drone pada beberapa jarak dan ketinggian.
3. Mengukur batas deteksi: tingkat deteksi per kombinasi jarak dan tinggi, serta galat jarak.
4. Menyerahkan paket yang bisa dijalankan ulang: versi lingkungan, skrip, dunia, dan parameter kamera.

## Arsitektur sistem

```
PX4 SITL  <-->  Gazebo Sim (drone x500 + kamera menghadap bawah)
   ^                 |
   | MAVLink         | gambar + camera_info
   | (UDP 14540)     v
program Python    ros_gz_bridge --> ROS 2 (/camera/image, /camera/camera_info)
(pymavlink)                              |
                                         v
                                 detektor ArUco (OpenCV, DICT_4X4_50)
                                         |
                                         v
                                   CSV: id, x, y, z, yaw, piksel
```

Prinsip rancangan kode: tiga bagian terpisah, yaitu deteksi, pengendali, dan pengirim MAVLink. Hanya pengirim MAVLink dan sumber gambar yang berbeda antara simulasi dan drone asli.

## Skenario uji (rancangan, belum disetujui pembimbing)

| Parameter | Nilai |
|---|---|
| Titik awal dan marker | drone di titik A, marker di titik B |
| Jarak A ke B | 2 m dan 3 m |
| Tinggi terbang | 1 m, 2 m, 3 m |
| Kombinasi | 6 |
| Yang diukur | deteksi ya atau tidak, waktu deteksi pertama, galat jarak |
| Marker | ID 26, hitam 0,30 m. Marker kedua belum ditentukan |

## Struktur Bab III (mengikuti laporan acuan)

| Bagian | Isi |
|---|---|
| 3.2.1 | Instalasi dan konfigurasi PX4 SITL |
| 3.2.2 | Instalasi dan konfigurasi Gazebo |
| 3.2.3 | Pemilihan model quadcopter (`x500_mono_cam_down`) |
| 3.2.4 | Verifikasi sistem simulasi |
| 3.3 | Pelaksanaan simulasi misi terbang |
| 3.4 | Pengambilan dan pengolahan data |
| 3.5 | Analisis dan evaluasi hasil |

Laporan acuan memakai ArduPilot, jadi hanya strukturnya yang diikuti. Versi, perintah, dan angka berasal dari laptop sendiri.

## Hasil sementara

Semua hasil di bawah baru satu kali uji dan belum diulang.

| Uji | Hasil |
|---|---|
| Arm, take-off, land lewat MAVLink | tiga ACK diterima, naik 2,51 m, mendarat dan disarm |
| Mode Offboard, maju 4 m | maju 3,95 m dari target 4,0 m, simpangan samping 0,15 m, tinggi 2,47 m |
| Deteksi marker ID 26 saat hover | 321 deteksi, jarak kamera ke marker 0,19 sampai 2,65 m, 295 deteksi di atas 2 m |

## Batasan yang harus disebut jujur

- Jarak dan tinggi dari uji terbang berasal dari estimasi PX4 sendiri (`LOCAL_POSITION_NED`), belum dibandingkan dengan posisi Gazebo.
- Nilai `z` dari detektor dihitung dari ukuran marker di piksel dengan rumus pinhole. Itu bukan pengukuran terpisah, jadi belum bisa dipakai sebagai validasi akurasi.
- Deteksi tidak terjadi di setiap frame: sekitar 5,5 deteksi per detik, dan laju kamera turun ke 8 sampai 22 Hz saat detektor berjalan.
- Saat drone sudah mendarat di atas marker, detektor tidak melihat marker lagi (marker 0,30 m tidak muat di sudut pandang pada jarak sedekat itu).
- Kamera simulasi jauh lebih lebar daripada kamera drone asli, jadi jarak deteksi belum bisa dipindahkan langsung.
- PX4 belum mendukung Ubuntu 26.04 secara resmi. Hasil di laptop ini berjalan tanpa jaminan resmi.
- Jalur ROS 2 lewat uXRCE-DDS tidak dipakai. Perintah ke drone memakai MAVLink langsung.

## Yang belum dikerjakan

1. Ulangi uji arm, take-off, dan Offboard minimal tiga kali dan catat tiap hasil.
2. Skrip misi dengan jarak dan tinggi sebagai parameter, sesuai skenario.
3. Dua marker (besar dan kecil) dan uji deteksinya.
4. Pembanding posisi dari Gazebo, supaya galat bisa dihitung.
5. Pengujian berulang untuk semua kombinasi, satu CSV per percobaan, kegagalan ikut dicatat.
6. Analisis: tingkat deteksi per kombinasi, galat jarak, batas jarak dan tinggi tempat deteksi gagal.
7. Hasil deteksi menggerakkan drone, hanya bila pembimbing menyatakan itu termasuk lingkup.
8. Serah terima ke tim penerbangan dan penulisan Bab III sampai V.
