---
type: jurnal
sitasi: 
penulis: "Khairunnisa dan Hartono"
tahun: 2025
judul: "Kaji Pengolahan Citra Quadcopter v10 untuk Misi Terbang Object Detection ArUco Marker"
sumber: "Prosiding 16th IRWNS, 246-252 (prosiding Polban)"
tautan: https://jurnal.polban.ac.id/proceeding/article/download/6663/3987
status-baca: belum   # oleh Fitri. Ringkasan di bawah dari bacaan Claude: isi penuh (PDF)
relevansi: tinggi
dipakai-di: []
tags: [jurnal, topik/aruco, topik/precision-landing]
---
# Khairunnisa dan Hartono 2025 - Quadcopter v10 ArUco

**Satu kalimat:** Pendahulu di Polban: quadcopter v10 mendeteksi ArUco dengan kamera bawah lalu mendarat, diuji di tiga ketinggian.

**Sumber:** Prosiding 16th IRWNS, 246-252 (prosiding Polban) · [tautan](https://jurnal.polban.ac.id/proceeding/article/download/6663/3987)
**Catatan:** ringkasan ditulis 13 Des 2026 dari bacaan Claude (isi penuh (PDF)), belum dibaca sendiri oleh Fitri. Cocokkan angka dengan paper aslinya sebelum dikutip.

## Masalah yang mereka kerjakan
Membangun deteksi ArUco dan landing otomatis pada quadcopter v10.

## Metode dan perangkat
DJI F450, Pixhawk 2.4.8, Raspberry Pi 4, Logitech C270 di bawah. Python, OpenCV, DICT_6X6_250, ID 23, 15 cm, di tanah. Kalibrasi kamera Zhang 9x6. Uji di 1,5 m, 2 m, 3 m, di lapangan terbuka.

## Hasil utama
ID 23 terdeteksi konsisten di ketiga tinggi. Landing berhasil di 1,5 m dan 2 m, gagal di 3 m (kata penulis karena angin).

## Batasan dan kritik
Tanpa statistik galat touchdown, satu pembacaan pose per ketinggian, nilai z tidak cocok dengan tinggi nominal dan tidak dijelaskan, logika kontrol tidak diuraikan. Firmware v10 tidak terlihat di kutipan yang kubaca, cek di PDF sebelum menulisnya.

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
Khairunnisa, dan Hartono (2025). Kaji Pengolahan Citra Quadcopter v10 untuk Misi Terbang Object Detection ArUco Marker. Prosiding 16th IRWNS, 246-252.
