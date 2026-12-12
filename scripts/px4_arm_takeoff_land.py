#!/usr/bin/env python3
"""Langkah 7c: arm, take-off, tahan, lalu mendarat lewat MAVLink (pymavlink).

HANYA UNTUK SITL. Tidak memakai mode offboard.
Jalankan di tab dengan awalan (venv-px4), saat SITL sudah jalan.
Tinggi take-off ditentukan PX4 (parameter MIS_TAKEOFF_ALT, default 2.5 m).
Skrip tidak mengubah parameter apa pun.
Tekan Ctrl+C kapan saja: skrip mengirim perintah land lalu berhenti.
"""
import math
import sys
import time

from pymavlink import mavutil

ALAMAT = "udpin:0.0.0.0:14540"   # port onboard PX4 SITL (terlihat di log)
SYS_ID = 1                       # sistem PX4 (terbaca dari heartbeat)
COMP_ID = 1                      # komponen autopilot [dari ingatan], ACK akan membuktikan
NAIK_MINIMAL = 2.0               # m, dianggap berhasil naik bila kenaikan >= ini
BATAS_NAIK = 25.0                # detik maksimum menunggu naik
TAHAN_DETIK = 5.0                # detik menahan di atas
BATAS_TURUN = 40.0               # detik maksimum menunggu mendarat
NAN = float("nan")

mav = mavutil.mavlink
CMD_ARM = mav.MAV_CMD_COMPONENT_ARM_DISARM
CMD_TAKEOFF = mav.MAV_CMD_NAV_TAKEOFF
CMD_LAND = mav.MAV_CMD_NAV_LAND

status = {"z": None, "armed": None, "landed": None}
ack = {}


def nama_hasil(r):
    if r is None:
        return "tidak ada ACK"
    e = mav.enums["MAV_RESULT"].get(r)
    return "%s (%d)" % (e.name if e else "?", r)


def baca(m, detik):
    """Baca pesan selama `detik`, perbarui status, tampilkan STATUSTEXT dan ACK."""
    akhir = time.time() + detik
    while time.time() < akhir:
        msg = m.recv_match(blocking=True, timeout=0.2)
        if msg is None:
            continue
        t = msg.get_type()
        if t == "LOCAL_POSITION_NED":
            status["z"] = msg.z
        elif t == "HEARTBEAT" and msg.autopilot == mav.MAV_AUTOPILOT_PX4:
            status["armed"] = bool(msg.base_mode & mav.MAV_MODE_FLAG_SAFETY_ARMED)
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
        baca(m, 0.3)
        if perintah in ack:
            return ack[perintah]
    return None


def cetak_z(label, t0, z0):
    print("  t=%5.1f s  %s  tinggi=%.2f m  armed=%s"
          % (time.time() - t0, label, z0 - status["z"], status["armed"]))


def land(m):
    kirim(m, CMD_LAND, 0, 0, 0, NAN, NAN, NAN, 0)
    return tunggu_ack(m, CMD_LAND)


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
    print("  armed = True")

    # 2. TAKE-OFF
    print("2) TAKE-OFF (tinggi dari MIS_TAKEOFF_ALT)")
    kirim(m, CMD_TAKEOFF, 0, 0, 0, NAN, NAN, NAN, NAN)
    print("  hasil:", nama_hasil(tunggu_ack(m, CMD_TAKEOFF)))
    t0 = time.time()
    z_min = status["z"]
    naik_ok = False
    terakhir_cetak = 0.0
    while time.time() - t0 < BATAS_NAIK:
        baca(m, 0.2)
        z_min = min(z_min, status["z"])
        if time.time() - terakhir_cetak >= 1.0:
            cetak_z("naik   ", t0, z0)
            terakhir_cetak = time.time()
        if z0 - status["z"] >= NAIK_MINIMAL:
            naik_ok = True
            break
    if not naik_ok:
        print("GAGAL naik sampai %.1f m dalam %.0f detik. Kirim land." % (NAIK_MINIMAL, BATAS_NAIK))
        print("  hasil land:", nama_hasil(land(m)))
        return
    print("  naik OK, menunggu naik selesai 3 detik")
    baca(m, 3.0)
    z_min = min(z_min, status["z"])

    # 3. TAHAN
    print("3) TAHAN %.0f detik" % TAHAN_DETIK)
    t_tahan = time.time()
    while time.time() - t_tahan < TAHAN_DETIK:
        baca(m, 1.0)
        z_min = min(z_min, status["z"])
        cetak_z("tahan  ", t_tahan, z0)

    # 4. LAND
    print("4) LAND")
    print("  hasil:", nama_hasil(land(m)))
    t_land = time.time()
    mendarat = False
    terakhir_cetak = 0.0
    while time.time() - t_land < BATAS_TURUN:
        baca(m, 0.2)
        if time.time() - terakhir_cetak >= 2.0:
            cetak_z("turun  ", t_land, z0)
            terakhir_cetak = time.time()
        if status["armed"] is False:
            mendarat = True
            break
    baca(m, 1.0)

    print()
    print("RINGKASAN")
    print("  tinggi maksimum  : %.2f m" % (z0 - z_min))
    print("  tinggi akhir     : %.2f m" % (z0 - status["z"]))
    print("  armed di akhir   : %s" % status["armed"])
    print("  landed_state     : %s" % status["landed"])
    print("  mendarat + disarm:", "YA" if mendarat else "BELUM (tekan Land di QGC bila perlu)")


def main():
    m = mavutil.mavlink_connection(ALAMAT)
    if m.wait_heartbeat(timeout=10) is None:
        sys.exit("Tidak ada heartbeat dalam 10 detik. Apakah SITL jalan?")
    baca(m, 3.0)
    if status["z"] is None:
        sys.exit("LOCAL_POSITION_NED belum diterima.")
    if status["armed"]:
        sys.exit("Drone sudah armed. Hentikan SITL dan mulai ulang dulu.")
    z0 = status["z"]
    print("Awal: armed=%s  z=%.2f  landed_state=%s" % (status["armed"], z0, status["landed"]))
    try:
        jalankan(m, z0)
    except KeyboardInterrupt:
        print("\nDihentikan (Ctrl+C). Kirim land.")
        kirim(m, CMD_LAND, 0, 0, 0, NAN, NAN, NAN, 0)
        baca(m, 2.0)


if __name__ == "__main__":
    main()
