import pandas as pd
import streamlit as st

from common import fmt, load_data, month_label, pct, sales_data, store_display, summarize, t

st.title(t("sales_title"))
sales = sales_data()
st.sidebar.subheader(t("filters"))
minimum, maximum = sales["transaction_date"].min().date(), sales["transaction_date"].max().date()
period = st.sidebar.date_input(t("period"), (minimum, maximum), min_value=minimum, max_value=maximum)
stores, categories = sorted(sales["store_name"].unique()), sorted(sales["product_category"].unique())
selected_stores = st.sidebar.multiselect(t("stores"), stores, format_func=store_display)
selected_categories = st.sidebar.multiselect(t("categories"), categories)
if len(period) == 2:
    sales = sales.loc[sales["transaction_date"].dt.date.between(period[0], period[1])]
if selected_stores:
    sales = sales.loc[sales["store_name"].isin(selected_stores)]
if selected_categories:
    sales = sales.loc[sales["product_category"].isin(selected_categories)]
if sales.empty:
    st.info(t("no_rows"))
    st.stop()

gross, discount, net = sales["total_amount"].sum(), sales["discount_amount"].sum(), sales["final_amount"].sum()
metrics = st.columns(4)
metrics[0].metric(t("gross"), fmt(gross))
metrics[1].metric(t("discount"), fmt(discount))
metrics[2].metric(t("net"), fmt(net))
metrics[3].metric(t("weighted_rate"), pct(discount / gross if gross else 0))
st.subheader(t("monthly"))
monthly = sales.assign(month=sales["transaction_date"].dt.to_period("M").dt.to_timestamp()).groupby("month").agg(
    discount=("discount_amount", "sum"), net=("final_amount", "sum")
)
left, right = st.columns(2)
left.line_chart(monthly[["discount"]].rename(columns={"discount": t("discount_chart")}))
right.line_chart(monthly[["net"]].rename(columns={"net": t("net_chart")}))
all_rows = load_data()
last_month = all_rows["transaction_date"].max().to_period("M")
last_month_rows = int(((~all_rows["is_negative_margin"]) & all_rows["transaction_date"].dt.to_period("M").eq(last_month)).sum())
st.caption(t("partial_month").format(month=month_label(last_month), n=last_month_rows))

store_summary = summarize(sales, "store_name")[["gross", "net"]].rename(columns={"gross": t("gross_chart"), "net": t("net_chart")})
category_summary = summarize(sales, "product_category")[["gross", "net"]].rename(columns={"gross": t("gross_chart"), "net": t("net_chart")})
store_summary.index = [store_display(x) for x in store_summary.index]
left, right = st.columns(2)
left.subheader(t("store_chart"))
left.bar_chart(store_summary)
right.subheader(t("category_chart"))
right.bar_chart(category_summary)
for dimension, title in (("store_name", t("store_label")), ("product_category", t("category_label"))):
    table = summarize(sales, dimension).reset_index().rename(columns={
        dimension: title, "rows": t("rows"), "gross": t("gross"), "discount": t("discount"),
        "net": t("net"), "weighted_rate": t("weighted_rate"), "simple_rate": t("discount_rate_simple"),
    })
    if dimension == "store_name":
        table[title] = table[title].map(store_display)
    for column in (t("gross"), t("discount"), t("net")):
        table[column] = table[column].map(fmt)
    for column in (t("weighted_rate"), t("discount_rate_simple")):
        table[column] = table[column].map(pct)
    st.subheader(t("summary_table").format(dimension=title))
    st.dataframe(table, hide_index=True, width="stretch")
    st.caption(t("simple_note"))
