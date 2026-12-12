#!/usr/bin/env python3
"""Langkah 7d: take-off biasa, pindah ke mode Offboard, maju 4 m, hover, lalu mendarat.

HANYA UNTUK SITL. Jalankan di tab dengan awalan (venv-px4), saat SITL sudah jalan.
Urutan:
  1) ARM dan TAKE-OFF lewat perintah biasa (sama seperti langkah 7c).
  2) Kirim setpoint posisi "diam di tempat" 10 kali per detik selama 2 detik.
  3) Pindah ke mode Offboard (MAV_CMD_DO_SET_MODE, main mode 6).
  4) Kirim setpoint 4 m ke depan (searah hadap drone), terus 10 kali per detik.
  5) Hover 3 detik, lalu perintah land.
Skrip tidak mengubah parameter apa pun.
Tekan Ctrl+C kapan saja: skrip memastikan setpoint tetap mengalir, lalu land.
"""
import math
import sys
import time

from pymavlink import mavutil

ALAMAT = "udpin:0.0.0.0:14540"   # port onboard PX4 SITL (terbukti di langkah 7c)
SYS_ID = 1
COMP_ID = 1
JARAK_MAJU = 4.0                 # m, ke depan searah hadap saat mulai Offboard
TOLERANSI = 0.5                  # m, dianggap sampai bila selisih <= ini
BATAS_JARAK = 8.0                # m, bila menjauh dari titik mulai lebih dari ini: land
BATAS_MAJU = 25.0                # detik maksimum menunggu sampai
HOVER_DETIK = 3.0
NAIK_MINIMAL = 2.0
BATAS_NAIK = 25.0
BATAS_TURUN = 40.0
HZ = 10.0                        # laju kirim setpoint (docs: minimal 2 Hz; ini pilihan saya)
NAN = float("nan")

mav = mavutil.mavlink
CMD_ARM = mav.MAV_CMD_COMPONENT_ARM_DISARM
CMD_TAKEOFF = mav.MAV_CMD_NAV_TAKEOFF
CMD_LAND = mav.MAV_CMD_NAV_LAND
CMD_SET_MODE = mav.MAV_CMD_DO_SET_MODE

# Dari px4_custom_mode.h milik Fitri: main mode OFFBOARD = 6, AUTO = 4, sub LOITER = 3.
# custom_mode (32 bit): main mode di bit 16-23, sub mode di bit 24-31.
MAIN_AUTO = 4
MAIN_OFFBOARD = 6
SUB_LOITER = 3
# type_mask: abaikan kecepatan, percepatan, yaw_rate. Posisi dan yaw dipakai.
MASK_POSISI_YAW = 0b100111111000   # = 2552

status = {"x": None, "y": None, "z": None, "yaw": None,
          "armed": None, "landed": None, "mode": None}
ack = {}


def nama_hasil(r):
    if r is None:
        return "tidak ada ACK"
    e = mav.enums["MAV_RESULT"].get(r)
    return "%s (%d)" % (e.name if e else "?", r)


def main_mode():
    if status["mode"] is None:
        return None
    return (status["mode"] >> 16) & 0xFF


def sub_mode():
    if status["mode"] is None:
        return None
    return (status["mode"] >> 24) & 0xFF


def baca(m, detik):
    akhir = time.time() + detik
    while time.time() < akhir:
        msg = m.recv_match(blocking=True, timeout=0.05)
        if msg is None:
            continue
        t = msg.get_type()
        if t == "LOCAL_POSITION_NED":
            status["x"], status["y"], status["z"] = msg.x, msg.y, msg.z
        elif t == "ATTITUDE":
            status["yaw"] = msg.yaw
        elif t == "HEARTBEAT" and msg.autopilot == mav.MAV_AUTOPILOT_PX4:
            status["armed"] = bool(msg.base_mode & mav.MAV_MODE_FLAG_SAFETY_ARMED)
            status["mode"] = msg.custom_mode
        elif t == "EXTENDED_SYS_STATE":
            status["landed"] = msg.landed_state
        elif t == "STATUSTEXT":
            print("  [STATUSTEXT]", msg.text)
        elif t == "COMMAND_ACK":
            ack[msg.command] = msg.result
            print("  [ACK] perintah %d -> %s" % (msg.command, nama_hasil(msg.result)))


def kirim(m, perintah, p1=0, p2=0, p3=0, p4=0, p5=0, p6=0, p7=0):
    ack.pop(perintah, None)
    m.mav.command_long_send(SYS_ID, COMP_ID, perintah, 0, p1, p2, p3, p4, p5, p6, p7)


def tunggu_ack(m, perintah, detik=5.0):
    akhir = time.time() + detik
    while time.time() < akhir:
        baca(m, 0.2)
        if perintah in ack:
            return ack[perintah]
    return None


def setpoint(m, x, y, z, yaw):
    m.mav.set_position_target_local_ned_send(
        0, SYS_ID, COMP_ID, mav.MAV_FRAME_LOCAL_NED, MASK_POSISI_YAW,
        x, y, z, 0, 0, 0, 0, 0, 0, yaw, 0)


def alirkan(m, sp, detik):
    """Kirim setpoint sp=(x,y,z,yaw) HZ kali per detik selama `detik`, sambil membaca."""
    akhir = time.time() + detik
    while time.time() < akhir:
        setpoint(m, *sp)
        baca(m, 1.0 / HZ)


def land(m):
    kirim(m, CMD_LAND, 0, 0, 0, NAN, NAN, NAN, 0)
    return tunggu_ack(m, CMD_LAND)


def land_aman(m, sp):
    """Land tanpa memutus aliran setpoint selama masih di Offboard.

    Perilaku perintah land saat di Offboard BELUM terbukti di sini; bila setelah
    3 detik mode masih Offboard, pindah ke Hold dulu lalu land.
    """
    print("LAND (aliran setpoint tetap jalan sampai keluar dari Offboard)")
    kirim(m, CMD_LAND, 0, 0, 0, NAN, NAN, NAN, 0)
    akhir = time.time() + 3.0
    while time.time() < akhir:
        setpoint(m, *sp)
        baca(m, 1.0 / HZ)
    print("  ACK land:", nama_hasil(ack.get(CMD_LAND)),
          "| main mode sekarang:", main_mode(), "sub:", sub_mode())
    if main_mode() == MAIN_OFFBOARD:
        print("  Masih Offboard. Pindah ke Hold lalu land ulang.")
        kirim(m, CMD_SET_MODE, 1, MAIN_AUTO, SUB_LOITER)
        alirkan(m, sp, 1.0)
        print("  main mode:", main_mode(), "sub:", sub_mode())
        kirim(m, CMD_LAND, 0, 0, 0, NAN, NAN, NAN, 0)
        baca(m, 1.0)
    t0 = time.time()
    while time.time() - t0 < BATAS_TURUN:
        if main_mode() == MAIN_OFFBOARD:
            setpoint(m, *sp)
        baca(m, 0.2)
        if status["armed"] is False:
            return True
    return False


def cetak(label, t0, x_h, y_h, c, s):
    dx, dy = status["x"] - x_h, status["y"] - y_h
    maju = dx * c + dy * s
    samping = -dx * s + dy * c
    print("  t=%5.1f s  %s  tinggi=%.2f m  maju=%.2f m  samping=%.2f m  mode=%s/%s"
          % (time.time() - t0, label, -status["z"], maju, samping, main_mode(), sub_mode()))
    return maju, samping


def jalankan(m, z0):
    # 1. ARM
    print("1) ARM")
    kirim(m, CMD_ARM, 1)
    print("  hasil:", nama_hasil(tunggu_ack(m, CMD_ARM)))
    akhir = time.time() + 5
    while time.time() < akhir and not status["armed"]:
        baca(m, 0.3)
    if not status["armed"]:
        print("GAGAL arm. Baca baris [STATUSTEXT] di atas untuk alasannya.")
        return

    # 2. TAKE-OFF biasa
    print("2) TAKE-OFF (perintah biasa, tinggi dari MIS_TAKEOFF_ALT)")
    kirim(m, CMD_TAKEOFF, 0, 0, 0, NAN, NAN, NAN, NAN)
    print("  hasil:", nama_hasil(tunggu_ack(m, CMD_TAKEOFF)))
    t0 = time.time()
    naik_ok = False
    terakhir = 0.0
    while time.time() - t0 < BATAS_NAIK:
        baca(m, 0.2)
        if time.time() - terakhir >= 1.0:
            print("  t=%5.1f s  naik  tinggi=%.2f m" % (time.time() - t0, z0 - status["z"]))
            terakhir = time.time()
        if z0 - status["z"] >= NAIK_MINIMAL:
            naik_ok = True
            break
    if not naik_ok:
        print("GAGAL naik. Kirim land.")
        print("  hasil land:", nama_hasil(land(m)))
        return
    print("  naik OK, menunggu naik selesai 4 detik")
    baca(m, 4.0)

    # 3. Aliran setpoint "diam di tempat", lalu pindah ke Offboard
    x_h, y_h, z_h, yaw = status["x"], status["y"], status["z"], status["yaw"]
    c, s = math.cos(yaw), math.sin(yaw)
    sp_diam = (x_h, y_h, z_h, yaw)
    print("3) Kirim setpoint diam-di-tempat %.0f Hz selama 2 detik (mode sekarang %s/%s)"
          % (HZ, main_mode(), sub_mode()))
    print("  yaw awal = %.1f derajat (0 = utara)" % math.degrees(yaw))
    alirkan(m, sp_diam, 2.0)
    print("  Pindah ke Offboard (DO_SET_MODE: 1, %d, 0)" % MAIN_OFFBOARD)
    kirim(m, CMD_SET_MODE, 1, MAIN_OFFBOARD, 0)
    akhir = time.time() + 3.0
    while time.time() < akhir and main_mode() != MAIN_OFFBOARD:
        setpoint(m, *sp_diam)
        baca(m, 1.0 / HZ)
    print("  ACK set mode:", nama_hasil(ack.get(CMD_SET_MODE)),
          "| custom_mode=%s main=%s sub=%s" % (status["mode"], main_mode(), sub_mode()))
    if main_mode() != MAIN_OFFBOARD:
        print("GAGAL masuk Offboard. Drone masih di mode lain, kirim land biasa.")
        print("  hasil land:", nama_hasil(land(m)))
        return
    print("  Offboard AKTIF")

    # 4. Maju 4 m
    target = (x_h + JARAK_MAJU * c, y_h + JARAK_MAJU * s, z_h, yaw)
    print("4) MAJU %.1f m (setpoint dikirim terus)" % JARAK_MAJU)
    t_maju = time.time()
    terakhir = 0.0
    sampai = False
    batal = None
    while time.time() - t_maju < BATAS_MAJU:
        setpoint(m, *target)
        baca(m, 1.0 / HZ)
        if main_mode() != MAIN_OFFBOARD:
            batal = "keluar dari Offboard sendiri (mode %s/%s)" % (main_mode(), sub_mode())
            break
        if time.time() - terakhir >= 1.0:
            maju, samping = cetak("maju  ", t_maju, x_h, y_h, c, s)
            terakhir = time.time()
            if math.hypot(maju, samping) > BATAS_JARAK:
                batal = "menjauh lebih dari %.0f m" % BATAS_JARAK
                break
        dx, dy = status["x"] - x_h, status["y"] - y_h
        if abs(JARAK_MAJU - (dx * c + dy * s)) <= TOLERANSI:
            sampai = True
            break
    if batal:
        print("DIBATALKAN:", batal)
        land_aman(m, target)
        return
    print("  sampai =", sampai)

    # 5. Hover
    print("5) HOVER %.0f detik" % HOVER_DETIK)
    t_h = time.time()
    terakhir = 0.0
    while time.time() - t_h < HOVER_DETIK:
        setpoint(m, *target)
        baca(m, 1.0 / HZ)
        if time.time() - terakhir >= 1.0:
            cetak("hover ", t_h, x_h, y_h, c, s)
            terakhir = time.time()
    maju_akhir, samping_akhir = cetak("hover ", t_h, x_h, y_h, c, s)
    tinggi_hover = -status["z"]

    # 6. Land
    print("6) LAND")
    mendarat = land_aman(m, target)
    baca(m, 1.0)

    print()
    print("RINGKASAN")
    print("  masuk Offboard    : YA (custom_mode main=6)")
    print("  maju (searah hadap): %.2f m dari target %.1f m" % (maju_akhir, JARAK_MAJU))
    print("  simpangan samping : %.2f m" % samping_akhir)
    print("  tinggi saat hover : %.2f m" % tinggi_hover)
    print("  armed di akhir    : %s" % status["armed"])
    print("  mendarat + disarm :", "YA" if mendarat else "BELUM (tekan Land di QGC bila perlu)")


def main():
    m = mavutil.mavlink_connection(ALAMAT)
    if m.wait_heartbeat(timeout=10) is None:
        sys.exit("Tidak ada heartbeat dalam 10 detik. Apakah SITL jalan?")
    baca(m, 3.0)
    for k in ("x", "y", "z", "yaw", "mode"):
        if status[k] is None:
            sys.exit("Data %s belum diterima." % k)
    if status["armed"]:
        sys.exit("Drone sudah armed. Hentikan SITL dan mulai ulang dulu.")
    print("Awal: armed=%s  posisi=(%.2f, %.2f, %.2f)  yaw=%.1f derajat  mode=%s/%s"
          % (status["armed"], status["x"], status["y"], status["z"],
             math.degrees(status["yaw"]), main_mode(), sub_mode()))
    try:
        jalankan(m, status["z"])
    except KeyboardInterrupt:
        print("\nDihentikan (Ctrl+C). Land dengan aliran setpoint tetap jalan.")
        sp = (status["x"], status["y"], status["z"], status["yaw"])
        try:
            land_aman(m, sp)
        except KeyboardInterrupt:
            print("Ctrl+C kedua. Tekan Land di QGC.")


if __name__ == "__main__":
    main()
