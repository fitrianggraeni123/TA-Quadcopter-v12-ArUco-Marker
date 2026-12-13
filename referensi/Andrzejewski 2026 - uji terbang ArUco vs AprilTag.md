---
type: jurnal
sitasi: 
penulis: "Andrzejewski dkk."
tahun: 2026
judul: "Experimental Evaluation of Precision Positioning in Unmanned Aerial Systems Using Fiducial Markers"
sumber: "Electronics 15(8), 1582"
tautan: https://doi.org/10.3390/electronics15081582
status-baca: belum   # oleh Fitri. Ringkasan di bawah dari bacaan Claude: sebagian (halaman web)
relevansi: sedang
dipakai-di: []
tags: [jurnal, topik/aruco, topik/precision-landing]
---
# Andrzejewski dkk. 2026 - uji terbang ArUco vs AprilTag

**Satu kalimat:** Uji terbang nyata: landing dengan ArUco dan AprilTag jauh lebih presisi daripada GPS saja.

**Sumber:** Electronics 15(8), 1582 · [tautan](https://doi.org/10.3390/electronics15081582)
**Catatan:** ringkasan ditulis 13 Des 2026 dari bacaan Claude (sebagian (halaman web)), belum dibaca sendiri oleh Fitri. Cocokkan angka dengan paper aslinya sebelum dikutip.

## Masalah yang mereka kerjakan
Presisi landing GPS kurang baik, terutama di ketinggian rendah.

## Metode dan perangkat
Hexacopter dengan Cube Orange (ArduPilot), kamera Basler, Raspberry Pi 5. OpenCV 4.12.0 untuk ArUco. Hover sekitar 7 m. 3 seri x 10 landing per metode. Angin di bawah 0,7 m/s.

## Hasil utama
Landing GPS sekitar 0,2 sampai 1,2 m dari target. ArUco dan AprilTag sebagian besar dalam sekitar 0,16 m. Jarak deteksi marker 18 cm: ArUco 16 m, AprilTag 34,7 m (resolusi penuh).

## Batasan dan kritik
Penulis: satu pesawat, satu kamera, satu ukuran marker, cahaya tidak divariasikan. Platform ArduPilot, bukan PX4. Rujukan sisi uji terbang (Lucky).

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
Andrzejewski dkk. (2026). Experimental Evaluation of Precision Positioning in Unmanned Aerial Systems Using Fiducial Markers. Electronics 15(8), 1582.
