from pathlib import Path

import pandas as pd
import streamlit as st


ROOT = Path(__file__).resolve().parent
T = {
    "ID": {
        "app_title": "Analisis Efektivitas Diskon dan Kebocoran Pendapatan pada Transaksi Ritel Grocery",
        "short_title": "Efektivitas Diskon Grocery",
        "home": "Beranda",
        "sales_page": "Penjualan dan Diskon",
        "customers_page": "Pelanggan dan Loyalitas",
        "audit_page": "Transaksi Perlu Diaudit",
        "recommendations_page": "Rekomendasi dan Batasan",
        "about_page": "Tentang dan Dashboard Tableau",
        "language": "Bahasa / Language",
        "intro": "Analisis ini merangkum pola diskon dan pendapatan pada transaksi grocery, memisahkan baris yang perlu diverifikasi, serta membandingkan diskon dengan poin loyalitas. Angka penjualan hanya memakai transaksi normal; data tidak memuat biaya sehingga laba tidak dihitung.",
        "net": "Pendapatan bersih",
        "discount": "Total diskon",
        "weighted_rate": "Rasio diskon tertimbang",
        "normal_rows": "Baris normal",
        "audit_rows": "Baris perlu diaudit",
        "gross": "Pendapatan kotor",
        "findings": "Temuan utama",
        "normal_count_finding": "Baris penjualan normal",
        "discounted_rows": "baris normal memiliki diskon di atas nol.",
        "top_store": "Gerai dengan pendapatan bersih tertinggi",
        "top_category": "Kategori dengan pendapatan bersih tertinggi",
        "source": "Sumber: grocery_clean_for_bi.csv. Satu baris mewakili satu catatan transaksi.",
        "filters": "Filter penjualan normal",
        "period": "Periode",
        "stores": "Gerai",
        "categories": "Kategori produk",
        "all": "Semua",
        "monthly": "Diskon dan pendapatan bersih per bulan",
        "partial_month": "{month} berisi {n} baris normal dan merupakan bulan parsial.",
        "store_chart": "Pendapatan kotor dan bersih per gerai",
        "category_chart": "Pendapatan kotor dan bersih per kategori",
        "summary_table": "Ringkasan menurut {dimension}",
        "store_label": "Gerai",
        "category_label": "Kategori",
        "rows": "Jumlah baris",
        "discount_rate_simple": "Rata-rata rasio diskon per baris",
        "simple_note": "Rata-rata sederhana per baris berbeda dari rasio tertimbang, yaitu total diskon dibagi total nilai sebelum diskon.",
        "customer_intro": "Segmen satu kali dan berulang ditentukan dari frekuensi customer_id pada seluruh {rows} baris; nilai bersih dan rasio diskon dihitung dari baris normal.",
        "scatter": "Rasio diskon dan poin loyalitas",
        "loyalty_points": "Poin loyalitas",
        "pearson": "Korelasi Pearson",
        "spearman": "Korelasi Spearman",
        "correlation_note": "Kedua korelasi sangat lemah dan mendekati nol. Korelasi menunjukkan pola hubungan, bukan sebab-akibat.",
        "segments": "Perbandingan pelanggan satu kali dan berulang",
        "repeat": "Berulang",
        "one_time": "Satu kali",
        "customers": "Pelanggan",
        "average_net": "Rata-rata nilai bersih per pelanggan",
        "average_rate": "Rata-rata rasio diskon pelanggan",
        "audit_intro": "Transaksi ini memiliki nilai akhir negatif atau diskon yang melebihi nilai sebelum diskon. Ini adalah indikasi untuk diverifikasi, bukan bukti kerugian. Data tidak memuat biaya, jadi indikator ini bukan margin laba.",
        "audit_gross": "Nilai sebelum diskon",
        "audit_discount": "Diskon tercatat",
        "excess": "Kelebihan diskon terindikasi",
        "audit_table": "Rincian baris yang perlu diverifikasi",
        "date": "Tanggal",
        "customer": "ID pelanggan",
        "product": "Produk",
        "audit_store_chart": "Kelebihan diskon terindikasi per gerai",
        "recommendations": "Rekomendasi berprioritas",
        "priority": "Prioritas",
        "finding": "Temuan",
        "action": "Tindakan yang disarankan",
        "measure": "Yang dipantau",
        "limitations": "Batasan analisis",
        "limitation": "Batasan",
        "impact": "Dampak pada analisis",
        "not_covered": "Yang belum dicakup",
        "not_covered_text": "Dampak kausal promosi, profitabilitas, stok, dan retensi berbasis cohort belum diuji karena variabel pendukungnya tidak tersedia.",
        "about": "Tentang proyek",
        "author": "Pembuat",
        "tableau": "Dashboard Tableau Public",
        "screenshots": "Pratinjau dashboard Tableau",
        "dataset": "Sumber data dan lisensi",
        "dataset_text": "Dataset Grocery Store Sales dari Kaggle. Silakan tinjau ketentuan lisensi pada halaman sumber sebelum penggunaan ulang.",
        "tools": "Alat yang digunakan",
        "repo": "Repositori",
        "repo_placeholder": "Tautan repositori belum tersedia.",
        "data_error": "Data tidak dapat dimuat dari data/grocery_clean_for_bi.csv. Pastikan file tersedia dan dapat dibaca.",
        "no_rows": "Tidak ada baris normal untuk filter ini. Perluas periode, gerai, atau kategori.",
        "gross_chart": "Kotor",
        "net_chart": "Bersih",
        "discount_chart": "Diskon",
        "weighted_short": "Tertimbang",
        "sales_title": "Penjualan dan Diskon",
        "customers_title": "Pelanggan dan Loyalitas",
        "audit_title": "Transaksi Perlu Diaudit",
        "recommendations_title": "Rekomendasi dan Batasan",
        "about_title": "Tentang dan Dashboard Tableau",
        "audit_findings": [
            "Periksa {count} baris audit dan selisih diskon total {amount}.",
            "Tinjau promosi pada gerai dengan rasio diskon tertinggi: {name} ({rate}).",
            "Evaluasi diskon kategori dengan rasio tertinggi: {name} ({rate}).",
            "Jangan gunakan besaran diskon sebagai satu-satunya indikator loyalitas; korelasi Pearson adalah {value}.",
        ],
        "recommendation_actions": [
            ("Baris audit menunjukkan kelebihan diskon terindikasi sebesar {amount}.", "Audit aturan diskon dan validasi agar diskon tidak melebihi nilai sebelum diskon.", "Jumlah baris anomali dan nilai kelebihan diskon"),
            ("QuickStop Market memiliki rasio diskon tertinggi di antara gerai bernama.", "Tinjau komposisi promosi dan diskon pada gerai dengan rasio tinggi.", "Rasio diskon per gerai dan pendapatan bersih"),
            ("Beverages memiliki rasio diskon kategori tertinggi.", "Evaluasi diskon kategori berdasarkan kontribusi pendapatan bersih.", "Rasio diskon dan pendapatan bersih per kategori"),
            ("Korelasi diskon dan poin loyalitas mendekati nol.", "Jangan gunakan besaran diskon sebagai satu-satunya indikator keberhasilan loyalitas.", "Pembelian berulang dan nilai bersih per pelanggan"),
        ],
        "limitation_items": [
            ("Tidak tersedia transaction_id.", "Satu baris tidak dapat dipastikan sebagai satu transaksi utuh."),
            ("Tidak tersedia biaya pokok atau biaya operasional.", "Laba dan margin aktual tidak dapat dihitung."),
            ("Pemetaan aisle tidak konsisten.", "Kategori produk diturunkan dari nama produk."),
            ("Terdapat {n} store_name kosong.", "Sebagian penjualan tidak dapat diatribusikan ke gerai tertentu."),
            ("Bulan data terakhir hanya memiliki {n} baris.", "Bulan terakhir belum setara dengan bulan penuh."),
            ("Frekuensi customer_id menjadi pendekatan pembelian berulang.", "Retensi berbasis cohort dan jeda waktu belum dapat diukur."),
        ],
    },
    "EN": {
        "app_title": "Discount Effectiveness and Revenue Leakage in Grocery Retail Transactions",
        "short_title": "Grocery Discount Effectiveness",
        "home": "Home",
        "sales_page": "Sales and Discounts",
        "customers_page": "Customers and Loyalty",
        "audit_page": "Transactions for Audit",
        "recommendations_page": "Recommendations and Limitations",
        "about_page": "About and Tableau Dashboard",
        "language": "Bahasa / Language",
        "intro": "This analysis summarizes discount and revenue patterns in grocery transactions, separates rows that need verification, and compares discounts with loyalty points. Sales figures use normal transactions only; costs are unavailable, so profit is not calculated.",
        "net": "Net revenue",
        "discount": "Total discounts",
        "weighted_rate": "Weighted discount rate",
        "normal_rows": "Normal rows",
        "audit_rows": "Rows for audit",
        "gross": "Gross revenue",
        "findings": "Key findings",
        "normal_count_finding": "Normal sales rows",
        "discounted_rows": "of normal rows have a discount above zero.",
        "top_store": "Store with highest net revenue",
        "top_category": "Category with highest net revenue",
        "source": "Source: grocery_clean_for_bi.csv. Each row represents one transaction record.",
        "filters": "Normal sales filters",
        "period": "Period",
        "stores": "Stores",
        "categories": "Product categories",
        "all": "All",
        "monthly": "Monthly discounts and net revenue",
        "partial_month": "{month} contains {n} normal rows and is a partial month.",
        "store_chart": "Gross and net revenue by store",
        "category_chart": "Gross and net revenue by category",
        "summary_table": "Summary by {dimension}",
        "store_label": "Store",
        "category_label": "Category",
        "rows": "Rows",
        "discount_rate_simple": "Simple average row discount rate",
        "simple_note": "The simple average per row differs from the weighted rate, which is total discounts divided by total pre-discount value.",
        "customer_intro": "One-time and repeat segments use customer_id frequency across all {rows} rows; net values and discount rates use normal rows.",
        "scatter": "Discount rate and loyalty points",
        "loyalty_points": "Loyalty points",
        "pearson": "Pearson correlation",
        "spearman": "Spearman correlation",
        "correlation_note": "Both correlations are very weak and close to zero. Correlation describes an association pattern, not cause and effect.",
        "segments": "One-time and repeat customer comparison",
        "repeat": "Repeat",
        "one_time": "One-time",
        "customers": "Customers",
        "average_net": "Average net value per customer",
        "average_rate": "Average customer discount rate",
        "audit_intro": "These records have a negative final value or a discount above the pre-discount value. This is an indication to verify, not proof of loss. Costs are unavailable, so this indicator is not profit margin.",
        "audit_gross": "Pre-discount value",
        "audit_discount": "Recorded discounts",
        "excess": "Indicated excess discount",
        "audit_table": "Rows to verify",
        "date": "Date",
        "customer": "Customer ID",
        "product": "Product",
        "audit_store_chart": "Indicated excess discount by store",
        "recommendations": "Prioritized recommendations",
        "priority": "Priority",
        "finding": "Finding",
        "action": "Suggested action",
        "measure": "Monitor",
        "limitations": "Analysis limitations",
        "limitation": "Limitation",
        "impact": "Effect on analysis",
        "not_covered": "Not covered",
        "not_covered_text": "Causal promotion effects, profitability, inventory, and cohort-based retention were not tested because supporting variables are unavailable.",
        "about": "About the project",
        "author": "Creator",
        "tableau": "Tableau Public dashboard",
        "screenshots": "Tableau dashboard previews",
        "dataset": "Data source and license",
        "dataset_text": "Grocery Store Sales dataset from Kaggle. Review the source page's license terms before reuse.",
        "tools": "Tools used",
        "repo": "Repository",
        "repo_placeholder": "Repository link is not available yet.",
        "data_error": "Data could not be loaded from data/grocery_clean_for_bi.csv. Check that the file exists and is readable.",
        "no_rows": "No normal rows match these filters. Expand the period, stores, or categories.",
        "gross_chart": "Gross",
        "net_chart": "Net",
        "discount_chart": "Discount",
        "weighted_short": "Weighted",
        "sales_title": "Sales and Discounts",
        "customers_title": "Customers and Loyalty",
        "audit_title": "Transactions for Audit",
        "recommendations_title": "Recommendations and Limitations",
        "about_title": "About and Tableau Dashboard",
        "audit_findings": [
            "Review {count} audit rows and total indicated excess discount of {amount}.",
            "Review promotions at the store with the highest discount rate: {name} ({rate}).",
            "Evaluate discounts in the category with the highest rate: {name} ({rate}).",
            "Do not use discount size as the only loyalty measure; Pearson correlation is {value}.",
        ],
        "recommendation_actions": [
            ("Audit rows show indicated excess discounts of {amount}.", "Audit discount rules and validate that discounts do not exceed pre-discount values.", "Anomaly row count and indicated excess discount"),
            ("QuickStop Market has the highest discount rate among named stores.", "Review promotion mix and discounts at stores with high rates.", "Discount rate by store and net revenue"),
            ("Beverages has the highest category discount rate.", "Evaluate category discounts against net revenue contribution.", "Discount rate and net revenue by category"),
            ("Discount and loyalty point correlation is close to zero.", "Do not use discount size as the only measure of loyalty success.", "Repeat purchases and net value per customer"),
        ],
        "limitation_items": [
            ("No transaction_id is available.", "A row cannot be confirmed as a complete transaction."),
            ("No cost of goods or operating costs are available.", "Profit and actual margin cannot be calculated."),
            ("The aisle mapping is inconsistent.", "Product categories are derived from product names."),
            ("There are {n} missing store_name values.", "Some sales cannot be attributed to a specific store."),
            ("The last data month has only {n} rows.", "The last month is not comparable to a full month."),
            ("customer_id frequency is a proxy for repeat purchases.", "Cohort retention and time gaps cannot be measured."),
        ],
    },
}


def language():
    return st.session_state.get("language", "ID")


def t(key):
    return T[language()][key]


def fmt(value, decimals=2):
    rendered = f"{value:,.{decimals}f}"
    if language() == "ID":
        rendered = rendered.replace(",", "_").replace(".", ",").replace("_", ".")
    return rendered


def pct(value, decimals=2):
    return f"{fmt(value * 100, decimals)}%"


def month_label(period):
    month = period.strftime("%B")
    if language() == "ID":
        month = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"][period.month - 1]
    return f"{month} {period.year}"


@st.cache_data
def load_data():
    frame = pd.read_csv(ROOT / "data" / "grocery_clean_for_bi.csv", parse_dates=["transaction_date"])
    frame["store_name"] = frame["store_name"].fillna("Unknown")
    return frame


def sales_data():
    frame = load_data()
    return frame.loc[~frame["is_negative_margin"]].copy()


def store_display(value):
    if value == "Unknown":
        return "Gerai tidak tercatat" if language() == "ID" else "Store not recorded"
    return value


def summarize(frame, dimension):
    result = frame.groupby(dimension).agg(
        rows=("final_amount", "size"), gross=("total_amount", "sum"),
        discount=("discount_amount", "sum"), net=("final_amount", "sum"),
        simple_rate=("discount_rate", "mean"),
    )
    result["weighted_rate"] = result["discount"] / result["gross"]
    return result.sort_values("net", ascending=False)
