# Grocery Discount Effectiveness

**Analisis Efektivitas Diskon dan Kebocoran Pendapatan pada Transaksi Ritel Grocery**

A bilingual portfolio project that reviews discount patterns, net sales, customer purchase frequency, and transaction records that need verification. The app is designed for readers who want the business findings without needing to read the analysis code.

[Tableau Public dashboard](https://public.tableau.com/app/profile/eriel.s.dewantoro/viz/RetailMarginDiscountEffectivenessDashboard/Halaman1-SalesDiscountOverview_) · [Dataset on Kaggle](https://www.kaggle.com/datasets/pratyushpuri/grocery-store-sales-dataset-in-2025-1900-record) · [Creator on LinkedIn](https://www.linkedin.com/in/eriel-setiawan-dewantoro/)

**Public Streamlit app:** a public app link is not available yet. Run it locally using the instructions below.

## Dashboard preview

![Sales and discount overview](assets/tableau_1.png)

![Discount audit and customer behavior](assets/tableau_2.png)

## What this project examines

The analysis uses grocery transaction records to describe how discounts relate to sales and loyalty points. It separates regular sales from a small set of records that need verification and gives practical review suggestions. It does not claim that discounts cause customer behavior or prove a financial loss.

## Key results

The dataset contains **1,980 rows**. The main sales analysis uses **1,967 normal rows**; **13 rows** are shown separately for audit review.

| Measure | Result |
| --- | ---: |
| Gross sales before discounts | 90,850.17 |
| Discounts recorded on normal rows | 8,797.22 |
| Net sales after discounts | 82,052.95 |
| Weighted discount rate | 9.68% |
| Indicated excess discount in audit rows | 15.64 |

The weighted discount rate is total discounts divided by total pre-discount sales. It is different from the simple average of each row's discount rate.

Other observations:

- GreenGrocer Plaza has the highest net sales among stores: **9,883.01**.
- Produce has the highest net sales among product categories: **27,937.21**.
- March 2025 has the largest monthly discount total: **488.51**. August 2025 is partial, with only **9 rows** in the source data.
- Pearson correlation between discount rate and loyalty points is **-0.033**, a very weak association. Correlation does not establish cause and effect.
- Customer segments use each customer ID's frequency across all 1,980 source rows: **168 repeat customers** and **1,630 one-time customers**. Segment sales measures use normal rows.

Values have no currency unit in the dataset, so this README does not assign one.

## How to read the audit results

The source column `is_negative_margin` flags a row when its final amount is negative or its discount exceeds the pre-discount amount. This project labels those records **Transactions for Audit**. The dataset does not contain cost data, so this flag is not a measure of profit margin. The 15.64 excess discount is an indication to verify against transaction records, not proof of a realized loss.

## Data source

The source is the [Grocery Store Sales Dataset on Kaggle](https://www.kaggle.com/datasets/pratyushpuri/grocery-store-sales-dataset-in-2025-1900-record). Product categories are derived from product names because the source aisle values are inconsistent. Review Kaggle's license terms on the dataset page before reusing or redistributing the data.

## Run locally

Use **Python 3.11 or later**. The tested dependencies are Streamlit 1.67.0 and pandas 3.1.1.

### Windows PowerShell

```powershell
git clone https://github.com/erielsdewantoro/grocery-discount-effectiveness.git
cd grocery-discount-effectiveness
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
streamlit run app.py
```

### macOS or Linux

```bash
git clone https://github.com/erielsdewantoro/grocery-discount-effectiveness.git
cd grocery-discount-effectiveness
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

The app reads `data/grocery_clean_for_bi.csv`. The source dataset files under `data/raw/` are excluded from this repository. The cleaned CSV required by the app is included.

## Deploy to Streamlit Community Cloud

1. Sign in to Streamlit Community Cloud and create an app from this GitHub repository.
2. Select the `main` branch and `app.py` as the app file.
3. Deploy. The app's data and screenshots are already stored in the repository at the paths it expects.

## Project structure

```text
.streamlit/config.toml       Streamlit theme
app.py                       App entry point and page navigation
common.py                    Cached data, Indonesian/English text, number formatting
views/                       Six application pages
assets/                      Tableau dashboard screenshots
data/                        Cleaned CSV read by the app
data-clean/                  Cleaned CSV from the earlier analysis phase
notebooks/                   Analysis notebook
requirements.txt             Tested app dependencies
```

Raw files in `data/raw/`, local secrets, Python caches, and environment instruction files are not included in the repository.

## Limitations

- There is no transaction ID, so a row cannot be confirmed as one complete transaction.
- Cost data is unavailable, so profit and actual margin cannot be calculated.
- Some store names are missing, which limits store attribution.
- The final month is partial and is not directly comparable with a full month.
- Repeat purchase is based on customer ID frequency, not a cohort or time-based retention analysis.
- The analysis is descriptive. It does not estimate causal promotion effects, inventory, or profitability.

## Tools

Python, pandas, Streamlit, Tableau Public.

## Bahasa Indonesia

### Ringkasan proyek

Proyek portofolio ini menganalisis pola diskon, penjualan bersih, frekuensi pembelian pelanggan, dan catatan transaksi yang perlu diverifikasi. Aplikasi disusun agar pembaca dapat memahami temuan bisnis tanpa harus membaca kode analisis.

[Dashboard Tableau Public](https://public.tableau.com/app/profile/eriel.s.dewantoro/viz/RetailMarginDiscountEffectivenessDashboard/Halaman1-SalesDiscountOverview_) · [Dataset Kaggle](https://www.kaggle.com/datasets/pratyushpuri/grocery-store-sales-dataset-in-2025-1900-record) · [Profil LinkedIn pembuat](https://www.linkedin.com/in/eriel-setiawan-dewantoro/)

**Aplikasi Streamlit publik:** tautan aplikasi belum tersedia. Jalankan aplikasi secara lokal dengan panduan di bawah.

### Temuan utama

Dataset berisi **1.980 baris**. Analisis penjualan utama memakai **1.967 baris normal**. Sebanyak **13 baris** dipisahkan untuk pemeriksaan audit.

| Ukuran | Hasil |
| --- | ---: |
| Penjualan kotor sebelum diskon | 90.850,17 |
| Diskon tercatat pada baris normal | 8.797,22 |
| Penjualan bersih setelah diskon | 82.052,95 |
| Rasio diskon tertimbang | 9,68% |
| Kelebihan diskon terindikasi pada baris audit | 15,64 |

Rasio diskon tertimbang adalah total diskon dibagi total nilai sebelum diskon. Nilainya berbeda dari rata-rata sederhana rasio diskon per baris.

Temuan lain:

- GreenGrocer Plaza mencatat penjualan bersih tertinggi di antara gerai, sebesar **9.883,01**.
- Produce mencatat penjualan bersih tertinggi di antara kategori produk, sebesar **27.937,21**.
- Total diskon bulanan tertinggi terjadi pada **Maret 2025**, sebesar **488,51**. Agustus 2025 belum mencakup satu bulan penuh dan hanya memiliki **9 baris** dalam data sumber.
- Korelasi Pearson antara rasio diskon dan poin loyalitas sebesar **-0,033**, yang berarti hubungannya sangat lemah. Korelasi tidak membuktikan sebab-akibat.
- Segmen pelanggan ditentukan dari frekuensi customer_id di seluruh 1.980 baris sumber: **168 pelanggan berulang** dan **1.630 pelanggan satu kali**. Ukuran penjualan per segmen dihitung dari baris normal.

Data tidak mencantumkan satuan mata uang, sehingga angka dalam proyek ini tidak diberi nama atau simbol mata uang.

### Cara memahami hasil audit

Kolom sumber `is_negative_margin` menandai baris dengan nilai akhir negatif atau diskon yang melebihi nilai sebelum diskon. Di aplikasi, catatan ini disebut **Transaksi Perlu Diaudit**. Dataset tidak memiliki data biaya, jadi penanda tersebut bukan ukuran margin laba. Kelebihan diskon 15,64 adalah indikasi yang perlu dicocokkan dengan catatan transaksi, bukan bukti kerugian yang telah terjadi.

### Sumber data

Data berasal dari [Grocery Store Sales Dataset di Kaggle](https://www.kaggle.com/datasets/pratyushpuri/grocery-store-sales-dataset-in-2025-1900-record). Kategori produk diturunkan dari nama produk karena nilai aisle pada sumber tidak konsisten. Periksa ketentuan lisensi Kaggle pada halaman dataset sebelum menggunakan ulang atau membagikan data.

### Menjalankan secara lokal

Gunakan **Python 3.11 atau lebih baru**. Dependensi yang diuji adalah Streamlit 1.67.0 dan pandas 3.1.1.

#### Windows PowerShell

```powershell
git clone https://github.com/erielsdewantoro/grocery-discount-effectiveness.git
cd grocery-discount-effectiveness
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
streamlit run app.py
```

#### macOS atau Linux

```bash
git clone https://github.com/erielsdewantoro/grocery-discount-effectiveness.git
cd grocery-discount-effectiveness
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Aplikasi membaca `data/grocery_clean_for_bi.csv`. File sumber di dalam `data/raw/` tidak disertakan di repo. CSV bersih yang dibutuhkan aplikasi tersedia di repo.

### Deploy ke Streamlit Community Cloud

1. Masuk ke Streamlit Community Cloud, lalu buat aplikasi dari repo GitHub ini.
2. Pilih branch `main` dan file aplikasi `app.py`.
3. Deploy. Data dan screenshot sudah berada di jalur yang dibaca aplikasi.

### Struktur proyek

```text
.streamlit/config.toml       Tema Streamlit
app.py                       Entry point dan navigasi halaman
common.py                    Data cache, teks ID/EN, format angka
views/                       Enam halaman aplikasi
assets/                      Screenshot dashboard Tableau
data/                        CSV bersih yang dibaca aplikasi
data-clean/                  CSV bersih dari fase analisis sebelumnya
notebooks/                   Notebook analisis
requirements.txt             Dependensi aplikasi yang sudah diuji
```

File mentah di `data/raw/`, secrets lokal, cache Python, dan file instruksi lingkungan tidak disertakan dalam repo.

### Batasan

- Tidak ada ID transaksi, sehingga satu baris belum tentu dapat dipastikan sebagai satu transaksi utuh.
- Data biaya tidak tersedia, sehingga laba dan margin aktual tidak dapat dihitung.
- Sebagian nama gerai kosong, sehingga atribusi penjualan per gerai terbatas.
- Bulan terakhir hanya terisi sebagian dan tidak setara untuk dibandingkan dengan bulan penuh.
- Pembelian berulang dihitung dari frekuensi customer_id, bukan analisis cohort atau retensi berbasis waktu.
- Analisis ini bersifat deskriptif. Dampak kausal promosi, stok, dan profitabilitas tidak dihitung.

## Pembuat

Eriel Setiawan Dewantoro · [LinkedIn](https://www.linkedin.com/in/eriel-setiawan-dewantoro/)
