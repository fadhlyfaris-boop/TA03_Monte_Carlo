import numpy as np
import pandas as pd
import os

print("=" * 70)
print("             VALIDASI HASIL SIMULASI MONTE CARLO")
print("=" * 70)

# Konfigurasi
JUMLAH_SIMULASI = 10000
JUMLAH_PASIEN = 100
ANGGARAN = 1_500_000
TOLERANSI = 1e-9

# Membaca hasil simulasi
file_path = "simulasi/hasil_simulasi.csv"

if not os.path.exists(file_path):
    raise FileNotFoundError("File hasil_simulasi.csv tidak ditemukan.")

df = pd.read_csv(file_path)

total_klaim = df["Total_Klaim"].to_numpy()
status_anggaran = df["Melebihi_Anggaran"].astype(bool).to_numpy()

# Menghitung ulang hasil
jumlah_data = len(df)
jumlah_melebihi = np.sum(total_klaim > ANGGARAN)
jumlah_tidak_melebihi = np.sum(total_klaim <= ANGGARAN)

probabilitas = jumlah_melebihi / jumlah_data
probabilitas_dari_kolom = status_anggaran.mean()

# Monte Carlo standard error
mc_se = np.sqrt(
    probabilitas * (1 - probabilitas) / jumlah_data
)

# Interval kepercayaan aproksimasi 95%
batas_bawah = max(0, probabilitas - 1.96 * mc_se)
batas_atas = min(1, probabilitas + 1.96 * mc_se)

# Validasi
hasil_validasi = {
    "Jumlah skenario tepat 10.000":
        jumlah_data == JUMLAH_SIMULASI,

    "Tidak ada nilai kosong":
        not df[["Total_Klaim", "Melebihi_Anggaran"]].isnull().any().any(),

    "Tidak ada total klaim negatif":
        np.all(total_klaim >= 0),

    "Jumlah skenario melebihi anggaran konsisten":
        jumlah_melebihi == status_anggaran.sum(),

    "Probabilitas konsisten":
        abs(probabilitas - probabilitas_dari_kolom) < TOLERANSI,

    "Jumlah skenario sesuai":
        jumlah_melebihi + jumlah_tidak_melebihi == jumlah_data
}

print("\n[1] HASIL PEMERIKSAAN")
print("-" * 70)

for nama, status in hasil_validasi.items():
    print(f"{nama:48}: {'LULUS' if status else 'GAGAL'}")

print("\n[2] HASIL PERHITUNGAN ULANG")
print("-" * 70)
print(f"Jumlah skenario       : {jumlah_data:,}")
print(f"Melebihi anggaran     : {jumlah_melebihi:,}")
print(f"Tidak melebihi        : {jumlah_tidak_melebihi:,}")
print(f"Probabilitas          : {probabilitas * 100:.2f}%")

print("\n[3] KESTABILAN ESTIMASI")
print("-" * 70)
print(f"Monte Carlo SE        : {mc_se * 100:.4f}%")
print(
    f"Interval kepercayaan 95%: "
    f"{batas_bawah * 100:.2f}% - {batas_atas * 100:.2f}%"
)

print("\n[4] KESIMPULAN VALIDASI")
print("-" * 70)

if all(hasil_validasi.values()):
    print("SELURUH PEMERIKSAAN BERHASIL.")
    print("Hasil simulasi konsisten dan dapat digunakan untuk analisis.")
else:
    print("TERDAPAT PEMERIKSAAN YANG GAGAL.")
    print("Periksa kembali hasil simulasi.")

print("\n" + "=" * 70)
print("VALIDASI SELESAI")
print("=" * 70)