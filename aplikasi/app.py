import os
import json
import base64
from io import BytesIO
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from flask import Flask, render_template, request
from scipy import stats


# =========================================================
# 1. KONFIGURASI APLIKASI
# =========================================================

app = Flask(__name__)

app.config["SECRET_KEY"] = "monte-carlo-insurance-ta03"

APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = APP_DIR.parent

PATH_PARAMETER = (
    PROJECT_ROOT
    / "simulasi"
    / "hasil_simulasi"
    / "parameter_gamma.json"
)

PATH_DATASET = (
    PROJECT_ROOT
    / "analisis"
    / "insurance_clean.csv"
)

STATIC_DIR = APP_DIR / "static"

STATIC_DIR.mkdir(exist_ok=True)


# =========================================================
# 2. MEMUAT PARAMETER GAMMA
# =========================================================

with open(PATH_PARAMETER, "r", encoding="utf-8") as file:
    parameter_gamma = json.load(file)

SHAPE = parameter_gamma["shape"]
LOC = parameter_gamma["loc"]
SCALE = parameter_gamma["scale"]


# =========================================================
# 3. MEMUAT DATASET BOOTSTRAP
# =========================================================

data = pd.read_csv(PATH_DATASET)

charges = data["charges"].dropna().values

if len(charges) == 0:
    raise ValueError("Dataset charges kosong.")

if not np.all(np.isfinite(charges)):
    raise ValueError("Dataset mengandung nilai tidak valid.")

if np.any(charges <= 0):
    raise ValueError("Dataset mengandung nilai charges tidak positif.")


# =========================================================
# 4. FUNGSI SIMULASI MONTE CARLO
# =========================================================

def jalankan_simulasi(
    jumlah_pasien,
    jumlah_simulasi,
    anggaran,
    random_seed=42
):

    rng_gamma = np.random.default_rng(random_seed)
    rng_bootstrap = np.random.default_rng(random_seed)

    total_gamma = np.zeros(jumlah_simulasi)
    total_bootstrap = np.zeros(jumlah_simulasi)

    # Membatasi ukuran matriks agar penggunaan RAM terkendali.
    ukuran_batch = max(
        1,
        min(5000, 500000 // jumlah_pasien)
    )

    for awal in range(0, jumlah_simulasi, ukuran_batch):

        akhir = min(
            awal + ukuran_batch,
            jumlah_simulasi
        )

        ukuran = akhir - awal

        # Simulasi distribusi Gamma
        sampel_gamma = (
            rng_gamma.gamma(
                shape=SHAPE,
                scale=SCALE,
                size=(ukuran, jumlah_pasien)
            )
            + LOC
        )

        total_gamma[awal:akhir] = sampel_gamma.sum(axis=1)

        # Simulasi Bootstrap
        sampel_bootstrap = rng_bootstrap.choice(
            charges,
            size=(ukuran, jumlah_pasien),
            replace=True
        )

        total_bootstrap[awal:akhir] = (
            sampel_bootstrap.sum(axis=1)
        )

    return total_gamma, total_bootstrap


# =========================================================
# 5. FUNGSI ANALISIS HASIL
# =========================================================

def analisis_hasil(total_klaim, anggaran):

    jumlah_simulasi = len(total_klaim)

    jumlah_melebihi = int(
        np.sum(total_klaim > anggaran)
    )

    probabilitas = (
        jumlah_melebihi / jumlah_simulasi
    )

    standar_error = np.sqrt(
        probabilitas * (1 - probabilitas)
        / jumlah_simulasi
    )

    ci_bawah = max(
        0,
        probabilitas - 1.96 * standar_error
    )

    ci_atas = min(
        1,
        probabilitas + 1.96 * standar_error
    )

    return {
        "rata_rata": float(np.mean(total_klaim)),
        "median": float(np.median(total_klaim)),
        "standar_deviasi": float(
            np.std(total_klaim, ddof=1)
        ),
        "minimum": float(np.min(total_klaim)),
        "maksimum": float(np.max(total_klaim)),
        "jumlah_melebihi": jumlah_melebihi,
        "probabilitas": float(probabilitas * 100),
        "ci_bawah": float(ci_bawah * 100),
        "ci_atas": float(ci_atas * 100)
    }


# =========================================================
# 6. FUNGSI MEMBUAT GRAFIK
# =========================================================

def buat_grafik(
    total_gamma,
    total_bootstrap,
    anggaran
):

    plt.figure(figsize=(11, 6))

    plt.hist(
        total_gamma,
        bins=50,
        alpha=0.60,
        label="Distribusi Gamma",
        density=True
    )

    plt.hist(
        total_bootstrap,
        bins=50,
        alpha=0.50,
        label="Bootstrap",
        density=True
    )

    plt.axvline(
        anggaran,
        linestyle="--",
        linewidth=2,
        label=f"Anggaran USD {anggaran:,.0f}"
    )

    plt.title(
        "Distribusi Total Klaim Hasil Simulasi Monte Carlo"
    )

    plt.xlabel("Total Klaim (USD)")
    plt.ylabel("Kepadatan Probabilitas")

    plt.legend()
    plt.grid(alpha=0.2)
    plt.tight_layout()

    buffer = BytesIO()

    plt.savefig(
        buffer,
        format="png",
        dpi=150
    )

    plt.close()

    buffer.seek(0)

    gambar_base64 = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    buffer.close()

    return gambar_base64


# =========================================================
# 7. ROUTE HALAMAN UTAMA
# =========================================================

@app.route("/", methods=["GET", "POST"])
def index():

    hasil = None
    grafik = None
    error = None

    nilai_pasien = 100
    nilai_anggaran = 1500000
    nilai_simulasi = 10000

    if request.method == "POST":

        try:

            nilai_pasien = int(
                request.form.get("jumlah_pasien", 100)
            )

            nilai_anggaran = float(
                request.form.get("anggaran", 1500000)
            )

            nilai_simulasi = int(
                request.form.get("jumlah_simulasi", 10000)
            )

            if not 1 <= nilai_pasien <= 1000:
                raise ValueError(
                    "Jumlah pasien harus antara 1 sampai 1000."
                )

            if nilai_anggaran <= 0:
                raise ValueError(
                    "Anggaran harus lebih besar dari nol."
                )

            if not 100 <= nilai_simulasi <= 100000:
                raise ValueError(
                    "Jumlah simulasi harus antara 100 sampai 100000."
                )

            # Menjalankan simulasi
            total_gamma, total_bootstrap = jalankan_simulasi(
                jumlah_pasien=nilai_pasien,
                jumlah_simulasi=nilai_simulasi,
                anggaran=nilai_anggaran
            )

            # Analisis kedua metode
            hasil_gamma = analisis_hasil(
                total_gamma,
                nilai_anggaran
            )

            hasil_bootstrap = analisis_hasil(
                total_bootstrap,
                nilai_anggaran
            )

            # Membuat grafik
            grafik = buat_grafik(
                total_gamma,
                total_bootstrap,
                nilai_anggaran
            )

            # Menentukan kesimpulan
            if (
                hasil_gamma["probabilitas"]
                >
                hasil_bootstrap["probabilitas"]
            ):
                metode_tertinggi = "Gamma"
            elif (
                hasil_gamma["probabilitas"]
                <
                hasil_bootstrap["probabilitas"]
            ):
                metode_tertinggi = "Bootstrap"
            else:
                metode_tertinggi = "Sama"

            hasil = {
                "jumlah_pasien": nilai_pasien,
                "anggaran": nilai_anggaran,
                "jumlah_simulasi": nilai_simulasi,
                "gamma": hasil_gamma,
                "bootstrap": hasil_bootstrap,
                "metode_tertinggi": metode_tertinggi
            }

        except ValueError as e:
            error = str(e)

        except Exception as e:
            error = f"Terjadi kesalahan: {str(e)}"

    return render_template(
        "index.html",
        hasil=hasil,
        grafik=grafik,
        error=error,
        nilai_pasien=nilai_pasien,
        nilai_anggaran=nilai_anggaran,
        nilai_simulasi=nilai_simulasi
    )


# =========================================================
# 8. MENJALANKAN SERVER
# =========================================================

if __name__ == "__main__":

    print("=" * 55)
    print("MONTE CARLO INSURANCE RISK SIMULATOR")
    print("=" * 55)

    print("Dataset Bootstrap :", len(charges), "data")
    print("Gamma Shape       :", SHAPE)
    print("Gamma Location    :", LOC)
    print("Gamma Scale       :", SCALE)

    print("=" * 55)
    print("Server berjalan di http://127.0.0.1:5000")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )