# Catatan Bimbingan Minggu ke-7

**Tanggal:** 21-11-2026 **[cek]**

Nama orang tidak dicantumkan.

Tanda **[cek]** berarti masih perlu dipastikan.

## A. Konsep Sistem

**Contoh cara kerja:** saat quadcopter berjalan dan ada tembok di depan, kamera dan lidar memberi perintah belok. Tertulis juga "Word Action Model" **[cek: World Action Model?]**

### GNC (Guidance, Navigation, Control)
- *Perception:* memahami lingkungan dari sensor di wahana
- *Navigation:* memperkirakan keadaan wahana sendiri
- *Guidance:* menentukan ke mana dan lewat jalur mana (*guidance law, trajectory generation, path planning/local replanning, task allocation, formation/consensus*)
- *Control:* mengikuti gerak yang diperintahkan dan menstabilkan badan wahana
- Quadcopter tidak stabil sendiri, sehingga *flight controller* yang menstabilkannya **[cek]**

### Lapisan sistem
- *Waypoint:* titik A, B, C
- *Flight mode manager:* pengaturan *landing*, baterai habis
- *Failsafe* dan *health monitor*
- Semantik: perintah berbahasa, misalnya "pergilah ke pohon itu", lalu AI menghindari halangan

### Perangkat
- ESC mengatur 4 motor BLDC (*brushless*); ada 2 sistem magnet yang membuatnya berputar, lalu memutar *propeller*
- *Airframe:* dinamika benda tegar 6-DOF, sumbu xyz sesuai kaidah tangan kanan
- Gangguan (*disturbances*)
- SBC (*single board computer*): Raspberry Pi atau Orange Pi

### Sensor (IMU di flight controller dan exteroceptive)
- Akselerometer (3 sumbu): diintegralkan menjadi kecepatan lalu jarak; jarak xyz terlihat di *flight log*
- Giroskop: sudut *roll, pitch, yaw*
- Kompas: ada di modul GPS
- Barometer: ketinggian, dihitung dari tekanan udara
- Lidar: ketinggian, memperbaiki pembacaan barometer
- Kamera (*exteroceptive*): membaca ID ArUco, lalu quadcopter mendarat

## B. Arahan Proposal

### Umum
- Fokus: kaji simulasi ROS 2, aerodinamika tidak dipermasalahkan
- Judul: *Quadcopter v12: Kaji Simulasi ROS2 dan Implementasi Uji Terbang Navigasi dan Precision Landing Berbasis ArUco Marker*
- Metode: kaji simulasi dan implementasi
- Benda: "DJI" (TA swarm anggota tim) **[cek]**
- Abstrak ditulis terakhir, letaknya di depan
- Hati-hati dengan kata "rancang bangun"
- Sempro: "saya akan menerbangkan". TA: "saya telah melakukan"

### Format
- Huruf awal tiap kata kapital kecuali kata bantu
- "Quadcopter" tidak dimiringkan
- Daftar pustaka pakai Mendeley, daftar isi tidak

### Bab 1
- Latar belakang maksimal 2 halaman, ikuti *prompt* dari pembimbing
  1. Pengantar yang spesifik, jangan "quadcopter adalah 4 motor"
  2. TA sebelumnya dan kelemahannya
  3. Simulasi saya
  4. Apa yang saya kerjakan (soal kata "dan": disatukan **[cek]**)
  5. Kerja satu tim; tujuan tiap TA harus jelas berbeda
- Bahas ROS langsung dari TA angkatan sebelumnya (ROS, Gazebo), lalu kaitkan dengan ArUco: "TA sebelumnya melakukan X, saya mengembangkannya untuk Y"
- Gaya pembahasan mengikuti TA sebelumnya
- Rumusan masalah berupa pertanyaan bertanda "?", maksimal 4
- Tujuan diawali kata kerja, satu untuk tiap pertanyaan
- Rumusan, tujuan, dan kesimpulan harus selaras
- Ruang lingkup (hal besar, misalnya ruangan) dibedakan dari batasan (hal kecil, misalnya meja)
- Ruang lingkup menyebut semua *software*
- Jangan asal menambah subbab (lihat Bab 1 laporan TA anggota tim **[cek]**)
- Fokus pada yang dikerjakan

### Tinjauan pustaka dan teori (tertulis 4.1 dan 4.2) **[cek: Bab 2?]**
- Penelitian lain: paragraf dan tabel ringkasan (referensi, konsep, hasil, kelemahan), diakhiri apa yang diperbaiki atau baru
- Karena judul memakai "dan", bahas keduanya
- Teori: quadcopter, *computer vision*, Jetson, *flight controller* Holybro Pixhawk 6C, kamera, lidar, GPS, RC. Untuk materi misi anggota lain, masuk "lain-lain" **[cek]**
- Simulasi: ROS 2, Gazebo, SITL, PX4, QGC. Harus bisa cepat menjawab alasan memilih masing-masing

### Metode dan pengujian
- Deskripsi dulu, baru diagram ("dapat dilihat pada Gambar ...")
- Python jadi pembeda; OpenCV, DroneKit, simulasi misi terbang
- Masukkan gambar *drone* asli ke Gazebo (di Bab 4); tidak perlu ditimbang, dimensi sudah dikerjakan anggota tim visi komputer
- ArUco untuk *landing*: 2 ID, besar saat mendekat, kecil agar presisi
- Tertulis juga: "aruco 1 pun cukup, lidarnya menghitung jarak aruco dan drone" **[cek]**
- Tiap ketinggian diuji 3 kali (jumlah ganjil), seperti TA pembanding
- Pastikan marker 20 cm (ukuran bendera pada TA pembanding) bisa terdeteksi, keluarkan angkanya; "bids" untuk ArUco **[cek]**
- Tabel DRO: berat, kecepatan, ketinggian dengan angka; hanya hal terukur, bukan struktur atau *safety*
- Bab 3 (hipotesis) opsional, boleh masuk Bab 1
