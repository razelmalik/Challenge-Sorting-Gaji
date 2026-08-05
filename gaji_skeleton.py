"""
Challenge: Urutkan Gaji Karyawan
=================================
Ada 10 object karyawan (campuran dari class Karyawan dan turunannya).
Tugas kalian: lengkapi fungsi urutkan_gaji() di bawah supaya
mengembalikan daftar karyawan tersebut, terurut dari GAJI TERTINGGI
ke gaji TERENDAH.

ATURAN:
- DILARANG pakai sorted() atau .sort() bawaan Python.
- Kalian HARUS urutkan sendiri pakai perbandingan manual (loop, dst).
- Panggil method hitung_gaji() ke tiap object buat dapetin nilai gajinya
  -- JANGAN pakai isinstance() buat bedain jenis karyawan.

Jalankan test_gaji.py buat ngecek jawaban kalian.
"""

GAJI_POKOK = 5_000_000
TUNJANGAN_OB = 500_000
TUNJANGAN_DOSEN = 3_000_000
TUNJANGAN_MANAGER = 6_000_000
TUNJANGAN_CEO = 15_000_000


class Karyawan:
    """Merepresentasikan karyawan biasa (tanpa tunjangan jabatan)."""

    def __init__(self, nama):
        self.nama = nama

    def hitung_gaji(self):
        """Gaji karyawan biasa = gaji pokok saja."""
        return GAJI_POKOK


class OB(Karyawan):
    """Merepresentasikan Office Boy/Girl."""

    def hitung_gaji(self):
        return super().hitung_gaji() + TUNJANGAN_OB


class Dosen(Karyawan):
    """Merepresentasikan dosen pengajar."""

    def hitung_gaji(self):
        return super().hitung_gaji() + TUNJANGAN_DOSEN


class Manager(Karyawan):
    """Merepresentasikan manager departemen."""

    def hitung_gaji(self):
        return super().hitung_gaji() + TUNJANGAN_MANAGER


class CEO(Karyawan):
    """Merepresentasikan CEO perusahaan."""

    def hitung_gaji(self):
        return super().hitung_gaji() + TUNJANGAN_CEO


# ============================================================
# DAFTAR 10 KARYAWAN (campuran parent & child, sengaja diacak)
# ============================================================

def buat_daftar_karyawan():
    return [
        Dosen("Sari"),
        Karyawan("Andi"),
        CEO("Hartono"),
        OB("Slamet"),
        Manager("Wati"),
        Dosen("Rudi"),
        OB("Painem"),
        Karyawan("Budi"),
        Dosen("Joko"),
        OB("Tono"),
    ]


# ============================================================
# TODO: LENGKAPI FUNGSI INI
# ============================================================

def urutkan_gaji(daftar_karyawan):
    """
    Mengembalikan daftar karyawan baru, terurut dari gaji TERTINGGI
    ke TERENDAH.

    WAJIB: implementasi manual (bukan sorted() / .sort() bawaan Python).
    """

    hasil = daftar_karyawan.copy()

    n = len(hasil)

    for i in range(n):
        for j in range(i + 1, n):
            if hasil[j].hitung_gaji() > hasil[i].hitung_gaji():
                hasil[i], hasil[j] = hasil[j], hasil[i]

    return hasil


# ============================================================
# DEMO (jalankan file ini langsung buat coba-coba manual)
# ============================================================

if __name__ == "__main__":
    karyawan_list = buat_daftar_karyawan()
    hasil = urutkan_gaji(karyawan_list)
    for k in hasil:
        print(f"{k.nama}: Rp{k.hitung_gaji():,}")
