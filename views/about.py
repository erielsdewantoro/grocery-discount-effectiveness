import streamlit as st

from common import ROOT, t

st.title(t("about_title"))
st.subheader(t("about"))
st.write(f"**{t('author')}:** Eriel Setiawan Dewantoro")
st.link_button("LinkedIn", "https://www.linkedin.com/in/eriel-setiawan-dewantoro/")
st.link_button(t("tableau"), "https://public.tableau.com/app/profile/eriel.s.dewantoro/viz/RetailMarginDiscountEffectivenessDashboard/Halaman1-SalesDiscountOverview_")
st.subheader(t("screenshots"))
for path in sorted((ROOT / "assets").glob("tableau_*.png"), key=lambda p: int(p.stem.split("_")[-1])):
    st.image(str(path), caption=path.stem.replace("_", " ").title(), width="stretch")
st.subheader(t("dataset"))
st.write(t("dataset_text"))
st.link_button("Kaggle", "https://www.kaggle.com/datasets/pratyushpuri/grocery-store-sales-dataset-in-2025-1900-record")
st.subheader(t("tools"))
st.write("Python, pandas, Streamlit, Tableau Public")
st.subheader(t("repo"))
st.link_button(t("repo"), "https://github.com/erielsdewantoro/grocery-discount-effectiveness")
st.link_button("LinkedIn", "https://www.linkedin.com/in/eriel-setiawan-dewantoro/")
