import streamlit as st

from common import fmt, language, load_data, t

st.title(t("audit_title"))
st.write(t("audit_intro"))
rows = load_data().loc[lambda d: d["is_negative_margin"]].copy()
rows["excess"] = rows["discount_amount"] - rows["total_amount"]
gross, discount, excess = rows["total_amount"].sum(), rows["discount_amount"].sum(), rows["excess"].sum()
metrics = st.columns(3)
metrics[0].metric(t("audit_rows"), fmt(len(rows), 0))
metrics[1].metric(t("audit_gross"), fmt(gross))
metrics[2].metric(t("audit_discount"), fmt(discount))
st.metric(t("excess"), fmt(excess))
display = rows[["transaction_date", "customer_id", "store_name", "product_category", "product_name", "total_amount", "discount_amount", "excess"]].rename(columns={
    "transaction_date": t("date"), "customer_id": t("customer"), "store_name": t("store_label"),
    "product_category": t("category_label"), "product_name": t("product"), "total_amount": t("audit_gross"),
    "discount_amount": t("audit_discount"), "excess": t("excess"),
})
unknown = "Gerai tidak tercatat"
display[t("store_label")] = display[t("store_label")].replace({"Unknown": unknown if language() == "ID" else "Store not recorded"})
for column in (t("audit_gross"), t("audit_discount"), t("excess")):
    display[column] = display[column].map(fmt)
st.subheader(t("audit_table"))
st.dataframe(display, hide_index=True, width="stretch")
by_store = rows.groupby("store_name")["excess"].sum().sort_values(ascending=False).to_frame(t("excess"))
by_store.index = [unknown if x == "Unknown" and language() == "ID" else "Store not recorded" if x == "Unknown" else x for x in by_store.index]
st.subheader(t("audit_store_chart"))
st.bar_chart(by_store, color="#B84A00")
