import streamlit as st

from common import fmt, load_data, pct, sales_data, t

st.title(t("customers_title"))
all_rows, sales = load_data(), sales_data()
st.write(t("customer_intro").format(rows=fmt(len(all_rows), 0)))
st.subheader(t("scatter"))
st.scatter_chart(sales, x="discount_rate", y="loyalty_points", x_label=t("weighted_rate"), y_label=t("loyalty_points"))
pearson = sales[["discount_rate", "loyalty_points"]].corr(method="pearson").iloc[0, 1]
spearman = sales[["discount_rate", "loyalty_points"]].corr(method="spearman").iloc[0, 1]
metrics = st.columns(2)
metrics[0].metric(t("pearson"), fmt(pearson, 3))
metrics[1].metric(t("spearman"), fmt(spearman, 3))
st.caption(t("correlation_note"))
counts = all_rows["customer_id"].value_counts().rename("row_count").to_frame()
counts["segment"] = counts["row_count"].gt(1).map({True: t("repeat"), False: t("one_time")})
customer_values = sales.groupby("customer_id").agg(net=("final_amount", "sum"), rate=("discount_rate", "mean"))
segments = counts.join(customer_values).fillna({"net": 0}).groupby("segment").agg(
    customers=("row_count", "size"), average_net=("net", "mean"), average_rate=("rate", "mean")
).reindex([t("repeat"), t("one_time")])
st.subheader(t("segments"))
st.bar_chart(segments[["customers"]].rename(columns={"customers": t("customers")}))
segments = segments.rename(columns={"customers": t("customers"), "average_net": t("average_net"), "average_rate": t("average_rate")})
segments[t("average_net")] = segments[t("average_net")].map(fmt)
segments[t("average_rate")] = segments[t("average_rate")].map(pct)
st.dataframe(segments.reset_index(names=t("segments")), hide_index=True, width="stretch")
