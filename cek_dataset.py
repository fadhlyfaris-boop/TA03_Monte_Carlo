import pandas as pd
import os

# ============================================================
# PEMERIKSAAN AWAL DATASET MEDICAL COST PERSONAL DATASETS
# ============================================================

print("=" * 65)
print("             PEMERIKSAAN DATASET ASURANSI")
print("=" * 65)

# Lokasi dataset
file_path = os.path.join("dataset", "insurance.csv")

# Memastikan file tersedia
if not os.path.exists(file_path):
    print("ERROR: File insurance.csv tidak ditemukan!")
    print("Pastikan file berada di dalam folder dataset.")
    raise SystemExit

# Membaca dataset
df = pd.read_csv(file_path)

# 1. Informasi ukuran dataset
print("\n[1] UKURAN DATASET")
print("-" * 65)
print(f"Jumlah baris    : {df.shape[0]}")
print(f"Jumlah kolom    : {df.shape[1]}")

# 2. Nama kolom
print("\n[2] NAMA KOLOM")
print("-" * 65)
print(df.columns.tolist())

# 3. Lima data pertama
print("\n[3] LIMA DATA PERTAMA")
print("-" * 65)
print(df.head().to_string(index=False))

# 4. Informasi tipe data
print("\n[4] INFORMASI TIPE DATA")
print("-" * 65)
print(df.info())

# 5. Pemeriksaan missing values
print("\n[5] PEMERIKSAAN MISSING VALUES")
print("-" * 65)
print(df.isnull().sum())

print(f"\nTotal missing values: {df.isnull().sum().sum()}")

# 6. Pemeriksaan data duplikat
print("\n[6] PEMERIKSAAN DATA DUPLIKAT")
print("-" * 65)
print(f"Jumlah data duplikat: {df.duplicated().sum()}")

# 7. Statistik deskriptif
print("\n[7] STATISTIK DESKRIPTIF")
print("-" * 65)
print(df.describe().to_string())

# 8. Pemeriksaan khusus kolom Charges
print("\n[8] ANALISIS AWAL KOLOM CHARGES")
print("-" * 65)

if "charges" in df.columns:
    charges = df["charges"]

    print(f"Jumlah data       : {charges.count()}")
    print(f"Rata-rata (Mean)  : {charges.mean():,.2f}")
    print(f"Standar Deviasi   : {charges.std():,.2f}")
    print(f"Nilai Minimum     : {charges.min():,.2f}")
    print(f"Nilai Maksimum    : {charges.max():,.2f}")
    print(f"Median            : {charges.median():,.2f}")

    print("\nPemeriksaan nilai tidak valid:")
    print(f"Charges kosong    : {charges.isnull().sum()}")
    print(f"Charges <= 0      : {(charges <= 0).sum()}")

else:
    print("ERROR: Kolom 'charges' tidak ditemukan!")

# 9. Pemeriksaan kategori
print("\n[9] DISTRIBUSI DATA KATEGORIK")
print("-" * 65)

for kolom in ["sex", "smoker", "region"]:
    if kolom in df.columns:
        print(f"\n{kolom.upper()}:")
        print(df[kolom].value_counts().to_string())

print("\n" + "=" * 65)
print("PEMERIKSAAN DATASET SELESAI")
print("=" * 65)