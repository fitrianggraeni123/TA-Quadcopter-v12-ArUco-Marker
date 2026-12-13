---
type: jurnal
sitasi: 
penulis: "Lv dkk."
tahun: 2024
judul: "Autonomous Landing of Quadrotor Unmanned Aerial Vehicles Based on Multi-Level Marker and Linear Active Disturbance Reject Control"
sumber: "Sensors 24(5), 1645"
tautan: https://doi.org/10.3390/s24051645
status-baca: belum   # oleh Fitri. Ringkasan di bawah dari bacaan Claude: sebagian (halaman web terpotong)
relevansi: tinggi
dipakai-di: []
tags: [jurnal, topik/marker-bersarang, topik/aruco, topik/precision-landing]
---
# Lv dkk. 2024 - marker multi-level LADRC

**Satu kalimat:** Quadrotor mendarat di kapal tanpa awak memakai papan ArUco tiga tingkat dan kontrol LADRC.

**Sumber:** Sensors 24(5), 1645 · [tautan](https://doi.org/10.3390/s24051645)
**Catatan:** ringkasan ditulis 13 Des 2026 dari bacaan Claude (sebagian (halaman web terpotong)), belum dibaca sendiri oleh Fitri. Cocokkan angka dengan paper aslinya sebelum dikutip.

## Masalah yang mereka kerjakan
Mendarat di platform yang bergerak dan terkena gangguan di laut.

## Metode dan perangkat
Papan 0,5 m: marker terbesar 175 mm (ID 19) di tengah, empat marker 35 mm (ID 1 sampai 4) di sudut, marker terkecil (ID 43) di tengah yang terbesar. Tiap tingkat dipakai di ketinggian berbeda. Pose dari EPnP, digabung Kalman filter. Simulasi Gazebo, uji darat 30 percobaan, uji di kapal tanpa GPS.

## Hasil utama
Galat RMS landing di darat 0,082 m (marker tunggal) dan 0,035 m (bertingkat). Di kapal: 0,057 m (LADRC) dan 0,11 m (PID). Marker terbesar terbaca sampai sekitar 7,7 m, terkecil sekitar 0,8 m.

## Batasan dan kritik
Penulis: gangguan di kapal lebih besar daripada di darat, kompensasi gelombang jadi pekerjaan lanjutan, data tidak dibuka karena privasi. Bukan PX4 secara khusus. Rujukan bagus untuk pembagian tugas tiap tingkat marker.

(tambahkan pendapatmu setelah membaca)

## Kata Inggris yang perlu diingat
-

## Kutipan siap pakai
(pilih sendiri setelah membaca, beri nomor halaman)

## Dipakai untuk
- Tinjauan pustaka (Tabel II.1) simulasi TA-3
- Bagian proposal: Bab ? subbab ?

## Format daftar pustaka
(sesuaikan gaya template TA-2020)
Lv dkk. (2024). Autonomous Landing of Quadrotor Unmanned Aerial Vehicles Based on Multi-Level Marker and Linear Active Disturbance Reject Control. Sensors 24(5), 1645.
