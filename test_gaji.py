"""
Test untuk Urutkan Gaji Karyawan
=================================
Jalankan: python test_gaji.py

Gak pakai unittest -- cuma if biasa + print PASS/FAIL biar gampang dibaca.
"""

import ast
import inspect
from gaji_skeleton import buat_daftar_karyawan, urutkan_gaji

jumlah_lolos = 0
jumlah_total = 0


def cek(nama_test, kondisi, keterangan=""):
    global jumlah_lolos, jumlah_total
    jumlah_total += 1
    if kondisi:
        print(f"[PASS] {nama_test}")
        jumlah_lolos += 1
    else:
        pesan = f"[FAIL] {nama_test}"
        if keterangan:
            pesan += f" -- {keterangan}"
        print(pesan)


print("========================================")
print("TES 1 — Fungsi Berhasil Dijalankan")
print("========================================")

karyawan_list = buat_daftar_karyawan()
hasil = None
error = None
try:
    hasil = urutkan_gaji(karyawan_list)
except NotImplementedError:
    error = "belum diimplementasi (masih NotImplementedError)"
except Exception as e:
    error = f"error saat dijalankan: {e}"

cek("urutkan_gaji() jalan tanpa error", hasil is not None, error or "")

if hasil is not None:
    print()
    print("========================================")
    print("TES 2 — Jumlah Karyawan Tetap 10")
    print("========================================")
    cek(
        "Jumlah hasil sama dengan jumlah input",
        len(hasil) == len(karyawan_list),
        f"input {len(karyawan_list)} karyawan, hasil {len(hasil)} karyawan",
    )

    print()
    print("========================================")
    print("TES 3 — Urutan Descending (Tertinggi ke Terendah)")
    print("========================================")
    gaji_hasil = [k.hitung_gaji() for k in hasil]
    urut_benar = all(gaji_hasil[i] >= gaji_hasil[i + 1] for i in range(len(gaji_hasil) - 1))
    cek("Setiap gaji >= gaji setelahnya", urut_benar, f"urutan gaji dari hasil: {gaji_hasil}")

    print()
    print("========================================")
    print("TES 4 — Gak Ada Karyawan yang Hilang atau Duplikat")
    print("========================================")
    gaji_input_terurut = sorted([k.hitung_gaji() for k in karyawan_list], reverse=True)
    cek(
        "Kumpulan nilai gaji sama persis dengan input (cuma beda urutan)",
        gaji_hasil == gaji_input_terurut,
        f"harusnya {gaji_input_terurut}, dapat {gaji_hasil}",
    )
else:
    print()
    print("(Tes 2-4 dilewati karena Tes 1 gagal)")

print()
print("========================================")
print("TES 5 — Jebakan: Dilarang Pakai sorted()/.sort() Bawaan")
print("========================================")
print("Kalau kalian pakai sorted() atau .sort() bawaan Python di dalam")
print("urutkan_gaji(), test ini bakal gagal walaupun hasilnya kebetulan benar.")
print()

source_code = inspect.getsource(urutkan_gaji)
tree = ast.parse(source_code)

pakai_sorted = False
pakai_dot_sort = False
for node in ast.walk(tree):
    if isinstance(node, ast.Call):
        if isinstance(node.func, ast.Name) and node.func.id == "sorted":
            pakai_sorted = True
        if isinstance(node.func, ast.Attribute) and node.func.attr == "sort":
            pakai_dot_sort = True

cek("Gak pakai sorted() bawaan", not pakai_sorted, "kedapatan MEMANGGIL sorted() -- harus manual!")
cek("Gak pakai .sort() bawaan", not pakai_dot_sort, "kedapatan MEMANGGIL .sort() -- harus manual!")

print()
print("========================================")
print(f"HASIL AKHIR: {jumlah_lolos} / {jumlah_total} test lolos")
print("========================================")

if jumlah_lolos == jumlah_total:
    print("Semua test lolos! urutkan_gaji() kalian sudah benar.")
elif jumlah_lolos == 0:
    print("Belum ada yang lolos — mulai dari fungsi urutkan_gaji() dulu.")
else:
    print("Sebagian lolos, sebagian belum — cek lagi test yang [FAIL] di atas.")
