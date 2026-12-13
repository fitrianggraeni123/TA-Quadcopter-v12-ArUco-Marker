---
type: jurnal
sitasi: 
penulis: "Khazetdinov dkk."
tahun: 2021
judul: "Embedded ArUco: a novel approach for high precision UAV landing"
sumber: "IEEE SIBCON 2021"
tautan: https://doi.org/10.1109/SIBCON50419.2021.9438855
status-baca: belum   # oleh Fitri. Ringkasan di bawah dari bacaan Claude: isi penuh (PDF)
relevansi: tinggi
dipakai-di: []
tags: [jurnal, topik/marker-bersarang, topik/aruco, topik/px4]
---
# Khazetdinov dkk. 2021 - e-ArUco bersarang

**Satu kalimat:** Marker ArUco kecil ditanam di tengah marker ArUco besar supaya tetap terdeteksi dari jauh sampai menyentuh tanah.

**Sumber:** IEEE SIBCON 2021 · [tautan](https://doi.org/10.1109/SIBCON50419.2021.9438855)
**Catatan:** ringkasan ditulis 13 Des 2026 dari bacaan Claude (isi penuh (PDF)), belum dibaca sendiri oleh Fitri. Cocokkan angka dengan paper aslinya sebelum dikutip.

## Masalah yang mereka kerjakan
Satu marker tidak bisa terdeteksi di semua jarak: yang besar hilang dari bingkai saat dekat, yang kecil tidak terbaca dari jauh.

## Metode dan perangkat
Gazebo, ROS Melodic, PX4 di Pixhawk, aruco_detect. Marker luar 45x45 cm, dalam 5x5 cm, dua ID berbeda, dictionary 7x7. Saat dekat, drone pindah dari marker luar ke marker dalam.

## Hasil utama
Jangkauan deteksi: marker dalam 0,2 sampai 1,3 m, luar 0,8 sampai 30 m, gabungan 0,2 sampai 30 m. 20 uji landing dari hover 2 m di simulasi, galat rata-rata 2,03 cm (simpangan baku 1,53 cm).

## Batasan dan kritik
Semua virtual, tanpa uji terbang. Satu ketinggian awal (2 m). ID marker luar harus punya sel tengah hitam. Cek ini untuk rancangan DICT_4X4 dengan marker dalam 45 mm di marker luar 200 mm.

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
Khazetdinov dkk. (2021). Embedded ArUco: a novel approach for high precision UAV landing. IEEE SIBCON 2021.
