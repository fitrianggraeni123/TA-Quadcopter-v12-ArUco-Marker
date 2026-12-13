---
type: jurnal
sitasi: 
penulis: "Wang dkk."
tahun: 2023
judul: "An Autonomous Tracking and Landing Method for Unmanned Aerial Vehicles Based on Visual Navigation"
sumber: "Drones 7(12), 703"
tautan: https://www.mdpi.com/2504-446X/7/12/703
status-baca: belum   # oleh Fitri. Ringkasan di bawah dari bacaan Claude: sebagian (halaman web terpotong)
relevansi: tinggi
dipakai-di: []
tags: [jurnal, topik/marker-bersarang, topik/aruco, topik/precision-landing]
---
# Wang dkk. 2023 - tracking dan landing ArUco bersarang

**Satu kalimat:** Multirotor mendarat di kendaraan darat bergerak tanpa GPS, memakai ArUco bersarang dua ukuran.

**Sumber:** Drones 7(12), 703 · [tautan](https://www.mdpi.com/2504-446X/7/12/703)
**Catatan:** ringkasan ditulis 13 Des 2026 dari bacaan Claude (sebagian (halaman web terpotong)), belum dibaca sendiri oleh Fitri. Cocokkan angka dengan paper aslinya sebelum dikutip.

## Masalah yang mereka kerjakan
Mendarat di platform bergerak ketika GPS tidak tersedia.

## Metode dan perangkat
ArUco bersarang: luar 150 mm, dalam 30 mm. Jika kedua terlihat, dipakai marker dalam. Perintah landing saat jarak ke pusat marker di bawah 0,3 m. Pixhawk4, Jetson Xavier NX, ROS dan MAVROS, kamera SY011HD.

## Hasil utama
Landing statis 0,03 sampai 0,04 m. Landing dinamis: 0,23 m di x dan 0,02 m di y. Tracking dalam sekitar 0,4 m.

## Batasan dan kritik
Penulis: pada kecepatan tertinggi target hilang lama karena ketinggian rendah dan FOV sempit; oklusi tidak ditangani; semua uji dalam ruangan kecil. Bukan Wang 2022 yang sudah ada di vault.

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
Wang dkk. (2023). An Autonomous Tracking and Landing Method for Unmanned Aerial Vehicles Based on Visual Navigation. Drones 7(12), 703.
