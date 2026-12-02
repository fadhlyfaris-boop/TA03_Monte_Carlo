# TA-03 Monte Carlo Insurance Risk Simulation

## Deskripsi

Proyek ini merupakan implementasi simulasi Monte Carlo untuk
mengestimasi risiko total klaim asuransi kesehatan berdasarkan
dataset Medical Cost Personal Datasets.

Simulasi dilakukan menggunakan dua pendekatan:

1. Distribusi Gamma (Parametric Simulation).
2. Bootstrap (Non-parametric Simulation).

Tujuan penelitian adalah memperkirakan probabilitas total klaim
dari sejumlah pasien melebihi batas anggaran perusahaan.

## Dataset

Medical Cost Personal Datasets

Jumlah data setelah cleaning: 1.337 baris.

Variabel utama: Charges.

## Metode Penelitian

- Data Cleaning
- Statistik Deskriptif
- Analisis Distribusi
- Estimasi Parameter Gamma
- Monte Carlo Simulation
- Bootstrap Simulation
- Validasi Hasil Simulasi

## Konfigurasi Penelitian

- Jumlah pasien: 100
- Jumlah simulasi: 10.000
- Anggaran: USD 1.500.000
- Random seed: 42

## Hasil Penelitian

| Metode | Probabilitas |
|---|---:|
| Gamma | 8,15% |
| Bootstrap | 8,25% |

## Teknologi

- Python
- Flask
- Pandas
- NumPy
- SciPy
- Matplotlib
- HTML
- CSS

## Aplikasi Web

Aplikasi dikembangkan menggunakan Flask untuk
menampilkan hasil simulasi Monte Carlo secara interaktif.

## Catatan

Hasil simulasi merupakan estimasi berdasarkan data historis
dan asumsi model. Hasil tidak menjamin kondisi klaim
asuransi pada masa mendatang.