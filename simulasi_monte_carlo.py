import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 70)
print("       SIMULASI MONTE CARLO RISIKO KLAIM ASURANSI")
print("=" * 70)

# ============================================================
# 1. KONFIGURASI SIMULASI
# ============================================================

JUMLAH_PASIEN = 100
JUMLAH_SIMULASI = 10000
ANGGARAN = 1_500_000
RANDOM_SEED = 42

np.random.seed(RANDOM_SEED)

os.makedirs("simulasi", exist_ok=True)
os.makedirs("visualisasi", exist_ok=True)

# ============================================================
# 2. MEMBACA DATASET BERSIH
# ============================================================

df = pd.read_csv("analisis/insurance_clean.csv")

charges = df["charges"].dropna().to_numpy()

print("\n[1] INFORMASI DATA")
print("-" * 70)
print(f"Jumlah data historis : {len(charges)}")
print(f"Mean charges         : USD{np.mean(charges):,.2f}")
print(f"Standar deviasi      : USD{np.std(charges, ddof=1):,.2f}")
print(f"Jumlah pasien        : {JUMLAH_PASIEN}")
print(f"Jumlah simulasi      : {JUMLAH_SIMULASI:,}")
print(f"Anggaran             : USD {ANGGARAN:,.2f}")

# ============================================================
# 3. PROSES MONTE CARLO
# ============================================================

print("\n[2] MENJALANKAN SIMULASI")
print("-" * 70)

# Mengambil sampel biaya medis historis secara acak
# Setiap baris mewakili satu skenario 100 pasien

sampel = np.random.choice(
    charges,
    size=(JUMLAH_SIMULASI, JUMLAH_PASIEN),
    replace=True
)

# Menghitung total klaim setiap skenario
total_klaim = np.sum(sampel, axis=1)

# ============================================================
# 4. ANALISIS HASIL SIMULASI
# ============================================================

jumlah_melebihi = np.sum(total_klaim > ANGGARAN)
probabilitas = jumlah_melebihi / JUMLAH_SIMULASI

print("\n[3] HASIL SIMULASI")
print("-" * 70)

print(f"Total skenario          : {JUMLAH_SIMULASI:,}")
print(f"Rata-rata total klaim   : USD {np.mean(total_klaim):,.2f}")
print(f"Median total klaim      : USD {np.median(total_klaim):,.2f}")
print(f"Standar deviasi         : USD {np.std(total_klaim, ddof=1):,.2f}")
print(f"Klaim minimum           : USD {np.min(total_klaim):,.2f}")
print(f"Klaim maksimum          : USD {np.max(total_klaim):,.2f}")

print(f"\nSkenario melebihi anggaran : {jumlah_melebihi:,}")
print(f"Skenario tidak melebihi    : {JUMLAH_SIMULASI - jumlah_melebihi:,}")
print(f"Probabilitas melebihi      : {probabilitas * 100:.2f}%")

# ============================================================
# 5. MENENTUKAN STATUS RISIKO
# ============================================================

if probabilitas >= 0.50:
    status = "RISIKO TINGGI"
elif probabilitas >= 0.20:
    status = "RISIKO SEDANG"
else:
    status = "RISIKO RENDAH"

print(f"Status risiko             : {status}")

# ============================================================
# 6. MENYIMPAN HASIL SIMULASI
# ============================================================

hasil = pd.DataFrame({
    "Skenario": np.arange(1, JUMLAH_SIMULASI + 1),
    "Total_Klaim": total_klaim,
    "Melebihi_Anggaran": total_klaim > ANGGARAN
})

hasil.to_csv("simulasi/hasil_simulasi.csv", index=False)

print("\n[4] PENYIMPANAN HASIL")
print("-" * 70)
print("File: simulasi/hasil_simulasi.csv")

# ============================================================
# 7. VISUALISASI HASIL
# ============================================================

plt.figure(figsize=(11, 6))

plt.hist(
    total_klaim,
    bins=50,
    edgecolor="black"
)

plt.axvline(
    ANGGARAN,
    linestyle="--",
    linewidth=2,
    label=f"Batas Anggaran: USD {ANGGARAN:,.0f}"
)

plt.title("Distribusi Total Klaim Asuransi - Monte Carlo")
plt.xlabel("Total Klaim (USD)")
plt.ylabel("Frekuensi")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisasi/03_histogram_monte_carlo.png",
    dpi=300
)

plt.show()

print("\n" + "=" * 70)
print("SIMULASI MONTE CARLO SELESAI")
print("=" * 70)