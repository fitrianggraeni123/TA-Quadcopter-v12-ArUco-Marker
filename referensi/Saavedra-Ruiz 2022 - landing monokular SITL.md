---
type: jurnal
sitasi: 
penulis: "Saavedra-Ruiz dkk."
tahun: 2022
judul: "Monocular visual autonomous landing system for quadcopter drones using software in the loop"
sumber: "IEEE Aerospace and Electronic Systems Magazine 37(5), 2-16"
tautan: https://arxiv.org/abs/2108.06616
status-baca: belum   # oleh Fitri. Ringkasan di bawah dari bacaan Claude: isi penuh (PDF arXiv)
relevansi: tinggi
dipakai-di: []
tags: [jurnal, topik/px4, topik/precision-landing]
---
# Saavedra-Ruiz dkk. 2022 - landing monokular SITL

**Satu kalimat:** Landing satu kamera divalidasi dulu di simulasi, lalu dipakai di drone nyata dengan parameter yang sama.

**Sumber:** IEEE Aerospace and Electronic Systems Magazine 37(5), 2-16 · [tautan](https://arxiv.org/abs/2108.06616)
**Catatan:** ringkasan ditulis 13 Des 2026 dari bacaan Claude (isi penuh (PDF arXiv)), belum dibaca sendiri oleh Fitri. Cocokkan angka dengan paper aslinya sebelum dikutip.

## Masalah yang mereka kerjakan
Mengurangi risiko uji fisik untuk sistem landing berbasis kamera.

## Metode dan perangkat
PX4 SITL, Gazebo, ROS, model F450. Pad persegi dikenali lewat SIFT dan homografi, bukan ArUco. Filter Kalman, kontrol visual servoing dengan P, PD, PID. Drone nyata: F450, Pixhawk 1, Odroid XU4.

## Hasil utama
Simulasi: offset landing sekitar 2 sampai 3 cm. Uji nyata (PD, 3 percobaan): sekitar 13 cm di X dan 16 cm di Y. Galat nyata sekitar lima kali simulasi. Parameter dipakai tanpa dituning ulang.

## Batasan dan kritik
Penulis: angin mengganggu arah, hanya tiga uji nyata, galat nyata diukur hanya setelah menyentuh tanah. Marker bukan ArUco. Berguna sebagai data selisih simulasi dan terbang untuk bab perbandingan.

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
Saavedra-Ruiz dkk. (2022). Monocular visual autonomous landing system for quadcopter drones using software in the loop. IEEE Aerospace and Electronic Systems Magazine 37(5), 2-16.
