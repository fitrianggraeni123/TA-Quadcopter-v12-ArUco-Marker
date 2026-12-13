# Referensi jurnal TA-3 (simulasi)

Diperbarui 13 Desember 2026. Hanya tautan dan catatan bacaan. File PDF tidak disimpan di repo ini karena hak ciptanya milik penerbit.

Kriteria: dekat dengan TA ini (PX4, SITL, Gazebo, ROS, atau ArUco untuk landing), terbit 2021 sampai 2026, dan berupa jurnal atau prosiding. Daftar ini sudah disaring dari daftar bacaan yang lebih panjang.

## Status bacaan

- Baca isi penuh: Nugroho, Khazetdinov, Saavedra-Ruiz, Khairunnisa dan Hartono
- Isi sebagian (halaman web terpotong): Lv, Wang, Andrzejewski
- Baru abstrak: Morales, Pradika

Angka di bawah dicatat dari bacaan itu. Cocokkan lagi dengan paper aslinya sebelum dikutip di proposal.

## A. Dipakai (9 jurnal)

| No | Referensi | Tautan | Catatan untuk TA ini |
|---|---|---|---|
| 1 | Nugroho dkk. (2026). Statistically validated comparative evaluation of fiducial markers for vision-based UAV precision landing in standardized PX4-ROS simulation. SINERGI 30(3), 717-730. | [artikel](https://publikasi.mercubuana.ac.id/index.php/sinergi/article/view/34439), [PDF](https://publikasi.mercubuana.ac.id/index.php/sinergi/article/download/34439/12742) | PX4 SITL, Gazebo, ROS Noetic (ROS 1) dengan MAVROS. Drone F450, kamera virtual 640x480, marker 30 cm. Lima percobaan per marker. ArUco peringkat dua. Hanya simulasi, tanpa distorsi lensa dan getaran. SINTA 1. |
| 2 | Khazetdinov dkk. (2021). Embedded ArUco: a novel approach for high precision UAV landing. IEEE SIBCON 2021. | [PDF](https://kpfu.ru//staff_files/F842132796/2021_Embedded_ArUco_a_novel_approach_for_high_precision_UAV_landing.pdf) | Marker bertingkat: luar 45 cm, dalam 5 cm. Gazebo, ROS Melodic, PX4. 20 uji landing dari 2 m, galat rata-rata 2,03 cm. Semua virtual. Marker luar harus punya sel tengah hitam. |
| 3 | Saavedra-Ruiz dkk. (2022). Monocular visual autonomous landing system for quadcopter drones using software in the loop. IEEE AESM 37(5), 2-16. | [abstrak](https://arxiv.org/abs/2108.06616), [PDF](https://arxiv.org/pdf/2108.06616v1) | PX4 SITL, Gazebo, ROS. Marker berupa pad persegi (SIFT), bukan ArUco. Galat landing sekitar 2 sampai 3 cm di simulasi dan sekitar 13 sampai 16 cm di uji nyata (3 percobaan). Data selisih simulasi dan terbang. |
| 4 | Lv dkk. (2024). Autonomous Landing of Quadrotor UAVs Based on Multi-Level Marker and LADRC. Sensors 24(5), 1645. | [artikel](https://pmc.ncbi.nlm.nih.gov/articles/PMC10935343/) | Marker tiga tingkat (175 mm, 35 mm, dan satu lagi di tengah). Galat RMS 0,082 m (marker tunggal) dan 0,035 m (bertingkat), 30 percobaan darat. Simulasi di Gazebo. |
| 5 | Wang dkk. (2023). An Autonomous Tracking and Landing Method for UAVs Based on Visual Navigation. Drones 7(12), 703. | [artikel](https://www.mdpi.com/2504-446X/7/12/703) | ArUco bertingkat 150 mm dan 30 mm. Pixhawk4, Jetson Xavier NX, ROS dan MAVROS. Perintah landing saat jarak ke pusat marker di bawah 0,3 m. Uji dalam ruangan. |
| 6 | Andrzejewski dkk. (2026). Experimental Evaluation of Precision Positioning in Unmanned Aerial Systems Using Fiducial Markers. Electronics 15(8), 1582. | [artikel](https://www.mdpi.com/2079-9292/15/8/1582) | ArUco dan AprilTag melawan GPS, ArduPilot, hexacopter. 30 landing per metode, sebagian besar dalam sekitar 0,16 m. Rujukan uji terbang nyata. Satu ukuran marker dan satu pesawat. |
| 7 | Morales dkk. (2023). Vision-Based Autonomous Following of a Moving Platform and Landing for an UAV. Sensors 23(2), 829. | [artikel](https://www.mdpi.com/1424-8220/23/2/829) | ArUco, diuji di simulasi (ROS, Gazebo, ArduPilot SiL) lalu di dunia nyata. Platform ArduPilot, bukan PX4. Baru abstrak. |
| 8 | Pradika dkk. (2026). ArUco Marker-Based Autonomous UAV Navigation for Reconnaissance Operations in Urban Terrain Environments. JAMAT 3(1), 12-25. | [artikel](https://journal.uny.ac.id/publications/jamat/article/view/3018) | PX4 Offboard, QGroundControl, DICT_5X5_250. 61 percobaan, sukses 70%. Gagal karena kecepatan gerak tidak cocok dengan frame rate pemrosesan citra. Uji dalam ruangan. Baru abstrak. |
| 9 | Khairunnisa dan Hartono (2025). Kaji Pengolahan Citra Quadcopter v10 untuk Misi Terbang Object Detection ArUco Marker. Prosiding 16th IRWNS, 246-252. | [PDF](https://jurnal.polban.ac.id/proceeding/article/download/6663/3987) | Pendahulu di Polban. DICT_6X6_250, ID 23, 15 cm, kamera Logitech C270, tinggi 1,5 m, 2 m, 3 m. Landing berhasil di 1,5 m dan 2 m, gagal di 3 m (angin). Tanpa statistik galat touchdown. Status prosiding, bukan jurnal terindeks. |

## B. Belum terverifikasi

Jangan dikutip sebelum dicek.

- Kose dkk. (2026), Sensors 26(10), 3188. Pencarian belum menemukan paper ini. Cari DOI-nya.
- Bento (2025), "Eyes on Deck". Yang ditemukan adalah disertasi magister berbahasa Portugis (SITL, ROS 2, Gazebo), bukan jurnal. Cek apakah ada versi jurnalnya.
- Dimmig dkk. (2025), IEEE RAM, dan Aliane (2024), Electronics 13(23), 4785. Belum dibuka.

## C. Dikeluarkan dari daftar

| Referensi | Alasan |
|---|---|
| Alviana dkk. (2026), JEECOM | Perencanaan rute A*, tanpa ArUco dan landing |
| Priambodo dkk. (2022) | Webots, bukan Gazebo |
| Hakim dan Priambodo (2025), JULIET | Tidak ada PX4 atau simulasi |
| Kalaitzakis dkk. (2021) | Hanya abstrak yang terbuka |
| Utami dan Hartono (2024), Pertiwi dan Hartono (2024) | Objek lingkaran merah, simulasi tipis |
| Hartono (2021), METAL | Uji GPS |
| Wubben dkk. (2019), Lebedev dkk. (2020), Garrido-Jurado dkk. (2014) | Lewat batas lima tahun. Garrido-Jurado boleh dikutip sebagai dasar ArUco kalau pembimbing setuju. |

## Catatan untuk Bab I dan II

- Dugaan celah (belum final): dari bacaan di atas, belum ada yang memakai ROS 2 dengan PX4 dan ArUco bertingkat di simulasi. Pastikan setelah bagian B terverifikasi.
- Rasio marker luar dan dalam di rujukan sekitar 5:1 (Wang 150:30, Lv 175:35). Rencana 200:45 sekitar 4,4:1.
- Hitungan sendiri, belum diuji: pada DICT_4X4 marker dalam 45 mm akan menutup sebagian bit tengah marker luar 200 mm. Uji apakah ID 45 masih terbaca.

## Template catatan per paper

Platform dan versi, marker (dictionary dan ukuran), jumlah percobaan, hasil utama, ada uji nyata atau tidak.
