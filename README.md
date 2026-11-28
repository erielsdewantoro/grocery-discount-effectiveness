# Efektivitas Diskon Grocery

**Analisis Efektivitas Diskon dan Kebocoran Pendapatan pada Transaksi Ritel Grocery**

## Project structure

```text
app.py
common.py
requirements.txt
README.md
.streamlit/config.toml
views/
  about.py
  audit.py
  customers.py
  home.py
  recommendations.py
  sales.py
assets/
  tableau_1.png
  tableau_2.png
data/
  grocery_clean_for_bi.csv
data-clean/
  grocery_clean_for_bi.csv
notebooks/
  analisis_efektivitas_diskon_grocery.ipynb
```

## Bahasa Indonesia

### Tujuan

Aplikasi ini menyajikan analisis transaksi grocery untuk stakeholder dan pembaca nonteknis. Halaman-halamannya merangkum pendapatan dan diskon, pola pelanggan, baris transaksi yang perlu diverifikasi, rekomendasi, batasan data, dan dashboard Tableau. Baris audit ditampilkan sebagai indikasi yang perlu diverifikasi, bukan bukti kerugian. Dataset tidak memiliki biaya, sehingga laba atau margin laba aktual tidak dihitung.

### Jalankan lokal

Gunakan Python 3.10 atau lebih baru.

```powershell
git clone https://github.com/erielsdewantoro/grocery-discount-effectiveness.git
cd grocery-discount-effectiveness
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
streamlit run app.py
```

Dataset yang dibaca aplikasi ada di `data/grocery_clean_for_bi.csv`. Untuk memuat ulang angka, perbarui file tersebut.

### Deploy ke Streamlit Community Cloud

1. Dorong folder proyek ini beserta `app.py`, `common.py`, `views/`, `data/`, `assets/`, dan `requirements.txt` ke repositori GitHub.
2. Di Streamlit Community Cloud, buat aplikasi dari repositori dan pilih `app.py` sebagai file utama.
3. Deploy aplikasi. Pastikan CSV dan gambar dashboard ikut berada di repositori pada jalur yang sama.

Dataset berasal dari [Grocery Store Sales Dataset di Kaggle](https://www.kaggle.com/datasets/pratyushpuri/grocery-store-sales-dataset-in-2025-1900-record). Periksa ketentuan lisensi pada halaman sumber sebelum distribusi atau penggunaan ulang.

## English

### Purpose

This app presents grocery transaction analysis for stakeholders and nontechnical readers. Its pages summarize revenue and discounts, customer patterns, transaction rows that need verification, recommendations, data limitations, and the Tableau dashboard. Audit rows are indications to verify, not proof of loss. The dataset has no cost fields, so profit and actual profit margin are not calculated.

### Run locally

Use Python 3.10 or later.

```powershell
git clone https://github.com/erielsdewantoro/grocery-discount-effectiveness.git
cd grocery-discount-effectiveness
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
streamlit run app.py
```

The app reads `data/grocery_clean_for_bi.csv`. Replace this file to refresh the figures.

### Deploy to Streamlit Community Cloud

1. Push this project folder, including `app.py`, `common.py`, `views/`, `data/`, `assets/`, and `requirements.txt`, to GitHub.
2. In Streamlit Community Cloud, create an app from the repository and select `app.py` as the main file.
3. Deploy the app. Keep the CSV and dashboard images at the same relative paths in the repository.

The dataset is [Grocery Store Sales Dataset on Kaggle](https://www.kaggle.com/datasets/pratyushpuri/grocery-store-sales-dataset-in-2025-1900-record). Review the source page's license terms before redistribution or reuse.

## Design note

Direction comes from the Tableau screenshots: warm off-white canvas, dark green for sales, and orange for audit figures so readers can distinguish review items from normal results. Design Read: analytical portfolio dashboard for nontechnical readers, ENERGY 1 / RHYTHM 2 / MOTION 1. A steady layout supports quick scanning; page composition varies where the content needs it.
