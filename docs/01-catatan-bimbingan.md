---
judul: Catatan bimbingan
diperbarui: 2026-12-12
status: draf
---

# Catatan bimbingan

Catatan arahan pembimbing dan keputusan tim yang memengaruhi TA simulasi. Tanggal yang belum tercatat ditulis apa adanya, tidak ditebak. Nama orang tidak dicantumkan.

## Arahan dan keputusan

| Tanggal | Topik | Isi | Dampak |
|---|---|---|---|
| belum dicatat | Sistem operasi | Pembimbing meminta memakai Ubuntu terbaru. Laptop memakai Ubuntu 26.04.1 | PX4 belum mendukung 26.04 secara resmi, tapi build dan SITL terbukti jalan |
| belum dicatat | Marker | Pembimbing meminta dua marker ArUco dengan ukuran berbeda (besar dan kecil), supaya deteksi tetap jalan saat mendarat | ID dan ukuran marker kedua belum ditentukan |
| 1 Des 2026 | Stack tim | Perangkat tim: Pixhawk 6C, firmware PX4, QGroundControl. Simulasi memakai SITL PX4. Companion computer: Jetson Orin Nano (rencana) | Simulasi pindah dari ArduPilot ke PX4. Bundle ArduPilot lama jadi cadangan |
| 2 Des 2026 | Jalur perintah | Dari sisi tim penerbangan: perintah ke drone lewat MAVLink dulu, bukan uXRCE-DDS. Pustaka (pymavlink atau MAVSDK) diputuskan setelah keduanya dicoba di SITL | pymavlink sudah dicoba dan jalan. MAVSDK belum |
| 2 Des 2026 | Firmware | Drone asli diarahkan ke rilis stabil PX4 v1.17.0, bukan versi beta. Keputusan akhir di pembimbing | Simulasi memakai v1.17.0 |
| 2 Des 2026 | Rancangan kode | Disarankan memisahkan kode jadi tiga bagian: deteksi ArUco (OpenCV), pengendali, dan pengirim MAVLink, supaya tidak bergantung pada ROS 2 | Dipakai sebagai prinsip rancangan |
| 6 Des 2026 | Skenario uji | Usulan sendiri: drone mulai di titik A, marker di titik B. Jarak A ke B 2 m dan 3 m, tinggi terbang 1 m, 2 m, dan 3 m (enam kombinasi). Ukuran marker dihitung kemudian | Belum diperiksa pembimbing |

## Pertanyaan yang belum dijawab

Perlu ditanyakan ke pembimbing sebelum pengujian dimulai:

1. Apakah lingkup simulasi saja memenuhi syarat? Simulasi dibandingkan dengan apa?
2. Apakah perhitungan jarak dan orientasi marker termasuk target TA?
3. ID kedua, ukuran kedua, dan tujuan dua marker.
4. Batas galat yang dianggap lolos. Disepakati sebelum uji, bukan sesudah.
5. Apakah Ubuntu 26.04.1 dengan PX4 v1.17.0 diterima sebagai dasar laporan, atau perlu cadangan (Ubuntu 24.04 atau Docker)?
6. Apakah jalur MAVLink tanpa ROS 2 lewat DDS diterima untuk simulasi?
7. Maksud "waypoint 2 m": jarak A ke B, atau hal lain?
8. Apakah drone cukup mendeteksi marker, atau juga harus bereaksi pada hasil deteksi?
9. Jadwal sidang progress. Catatan awal menyebut sekitar Januari, belum dikonfirmasi.

## Yang perlu disepakati dengan tim penerbangan

- Dictionary, ID, dan ukuran fisik marker.
- Konvensi sumbu (PX4 memakai NED, ROS 2 umumnya ENU) dan frame kamera.
- Versi OpenCV dan Python yang sama dengan Jetson.
- Jenis perintah yang dikirim program: Offboard atau Mission.
- Resolusi, FOV, dan arah pasang kamera drone asli. Kamera simulasi sangat lebar (sekitar 99,7 derajat), jadi jarak deteksi di simulasi belum bisa dipakai langsung untuk drone asli.

## Catatan dokumentasi

Laporan TA angkatan sebelumnya hanya dipakai sebagai acuan struktur bab. Versi dan perangkatnya berbeda dari stack sekarang, jadi angkanya tidak dicampur.
