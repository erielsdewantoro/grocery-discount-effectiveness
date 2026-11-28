import streamlit as st

from common import fmt, load_data, pct, sales_data, store_display, summarize, t

st.title(t("app_title"))
st.write(t("intro"))
all_rows, sales = load_data(), sales_data()
audit = all_rows.loc[all_rows["is_negative_margin"]]
gross, discount, net = sales["total_amount"].sum(), sales["discount_amount"].sum(), sales["final_amount"].sum()
metrics = st.columns(4)
metrics[0].metric(t("net"), fmt(net))
metrics[1].metric(t("discount"), fmt(discount))
metrics[2].metric(t("weighted_rate"), pct(discount / gross))
metrics[3].metric(f"{t('normal_rows')} / {t('audit_rows')}", f"{fmt(len(sales), 0)} / {fmt(len(audit), 0)}")
st.subheader(t("findings"))
stores, categories = summarize(sales, "store_name"), summarize(sales, "product_category")
discounted_share = sales["discount_amount"].gt(0).mean()
st.markdown(f"- **{t('normal_count_finding')}:** {fmt(len(sales), 0)}.")
st.markdown(f"- **{t('top_store')}:** {store_display(stores.index[0])}, {fmt(stores.iloc[0]['net'])}.")
st.markdown(f"- **{t('top_category')}:** {categories.index[0]}, {fmt(categories.iloc[0]['net'])}. {pct(discounted_share)} {t('discounted_rows')}")
st.link_button("LinkedIn", "https://www.linkedin.com/in/eriel-setiawan-dewantoro/")
st.caption(t("source"))
