---
type: jurnal
sitasi: 
penulis: "Nugroho dkk."
tahun: 2026
judul: "Statistically validated comparative evaluation of fiducial markers for vision-based UAV precision landing in standardized PX4-ROS simulation"
sumber: "SINERGI 30(3), 717-730 (SINTA 1)"
tautan: https://doi.org/10.22441/sinergi.2026.3.004
status-baca: belum   # oleh Fitri. Ringkasan di bawah dari bacaan Claude: isi penuh (PDF)
relevansi: tinggi
dipakai-di: []
tags: [jurnal, topik/px4, topik/aruco, topik/precision-landing]
---
# Nugroho dkk. 2026 - perbandingan marker PX4-ROS

**Satu kalimat:** Membandingkan lima marker (ArUco, AprilTag, ARTag, WhyCode, STag) untuk precision landing di simulasi PX4, dengan uji statistik.

**Sumber:** SINERGI 30(3), 717-730 (SINTA 1) · [tautan](https://doi.org/10.22441/sinergi.2026.3.004)
**Catatan:** ringkasan ditulis 13 Des 2026 dari bacaan Claude (isi penuh (PDF)), belum dibaca sendiri oleh Fitri. Cocokkan angka dengan paper aslinya sebelum dikutip.

## Masalah yang mereka kerjakan
Belum ada kerangka simulasi baku untuk membandingkan marker precision landing secara adil.

## Metode dan perangkat
Gazebo, PX4 SITL, ROS Noetic (ROS 1) dengan MAVROS. Drone F450, kamera virtual menghadap bawah 640x480, FOV horizontal 2,0 rad. Satu marker 30x30 cm, digeser 100 cm di x dan y untuk meniru galat GPS. Lima percobaan per marker. Analisis ANOVA dan Tukey HSD.

## Hasil utama
Galat X: AprilTag 2,99 cm, ArUco 3,18 cm (tidak beda nyata, p = 0,41). Galat Y: AprilTag 5,59 cm, ArUco 5,72 cm (beda nyata antar marker, p = 0,018). Waktu landing ArUco 20,4 s, AprilTag 21,8 s. Jarak deteksi ArUco 3,03 m, AprilTag 3,18 m.

## Batasan dan kritik
Penulis: hanya simulasi, tidak memodelkan cahaya, blur gerak, getaran, distorsi lensa. Yang terlihat dari bacaan: ROS 1 (bukan ROS 2), satu ukuran marker, hanya lima percobaan, ketinggian awal tidak disebut. Beda dari TA ini: ROS 2, dua marker bertingkat.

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
Nugroho dkk. (2026). Statistically validated comparative evaluation of fiducial markers for vision-based UAV precision landing in standardized PX4-ROS simulation. SINERGI 30(3), 717-730.
