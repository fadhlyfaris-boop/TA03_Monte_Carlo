import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 65)
print("       ANALISIS DAN PEMBERSIHAN DATA CHARGES")
print("=" * 65)

# Membaca dataset asli
df = pd.read_csv("dataset/insurance.csv")

# Membuat folder output
os.makedirs("analisis", exist_ok=True)
os.makedirs("visualisasi", exist_ok=True)

# 1. Memeriksa data duplikat
print("\n[1] PEMERIKSAAN DATA DUPLIKAT")
print("-" * 65)

duplikat = df[df.duplicated(keep=False)]

if len(duplikat) > 0:
    print(duplikat.to_string(index=False))
else:
    print("Tidak ditemukan data duplikat.")

# 2. Membersihkan data duplikat
df_bersih = df.drop_duplicates().copy()

print("\n[2] HASIL PEMBERSIHAN")
print("-" * 65)
print(f"Jumlah data awal       : {len(df)}")
print(f"Jumlah data setelah    : {len(df_bersih)}")
print(f"Data yang dihapus      : {len(df) - len(df_bersih)}")
print(f"Duplikat tersisa       : {df_bersih.duplicated().sum()}")

# 3. Memeriksa validitas Charges
print("\n[3] VALIDASI CHARGES")
print("-" * 65)

charges = df_bersih["charges"]

print(f"Jumlah data valid      : {charges.notna().sum()}")
print(f"Nilai kosong           : {charges.isna().sum()}")
print(f"Nilai nol atau negatif : {(charges <= 0).sum()}")

# 4. Statistik deskriptif
print("\n[4] STATISTIK DESKRIPTIF CHARGES")
print("-" * 65)

print(f"Mean          : {charges.mean():,.2f}")
print(f"Median        : {charges.median():,.2f}")
print(f"Std Dev       : {charges.std():,.2f}")
print(f"Minimum       : {charges.min():,.2f}")
print(f"Maksimum      : {charges.max():,.2f}")
print(f"Skewness      : {charges.skew():.4f}")
print(f"Varians       : {charges.var():,.2f}")

# 5. Menyimpan dataset bersih
output_csv = "analisis/insurance_clean.csv"
df_bersih.to_csv(output_csv, index=False)

print("\n[5] PENYIMPANAN DATA")
print("-" * 65)
print(f"Dataset bersih disimpan: {output_csv}")

# 6. Histogram Charges
plt.figure(figsize=(10, 6))
plt.hist(charges, bins=40, edgecolor="black")
plt.title("Distribusi Biaya Medis Pasien (Charges)")
plt.xlabel("Biaya Medis")
plt.ylabel("Frekuensi")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisasi/01_histogram_charges.png",
    dpi=300
)
plt.show()

# 7. Boxplot Charges
plt.figure(figsize=(10, 5))
plt.boxplot(charges, vert=False)
plt.title("Boxplot Biaya Medis Pasien (Charges)")
plt.xlabel("Biaya Medis")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

plt.savefig(
    "visualisasi/02_boxplot_charges.png",
    dpi=300
)
plt.show()

print("\n" + "=" * 65)
print("ANALISIS DAN PEMBERSIHAN SELESAI")
print("=" * 65)