import streamlit as st

from common import fmt, load_data, pct, sales_data, summarize, t

st.title(t("recommendations_title"))
all_rows, sales = load_data(), sales_data()
audit = all_rows.loc[all_rows["is_negative_margin"]]
excess = (audit["discount_amount"] - audit["total_amount"]).sum()
store_rates, category_rates = summarize(sales, "store_name"), summarize(sales, "product_category")
named = store_rates.drop(index="Unknown", errors="ignore")
best_store = named["weighted_rate"].idxmax()
best_category = category_rates["weighted_rate"].idxmax()
findings = [
    t("audit_findings")[0].format(count=fmt(len(audit), 0), amount=fmt(excess)),
    t("audit_findings")[1].format(name=best_store, rate=pct(named.loc[best_store, "weighted_rate"])),
    t("audit_findings")[2].format(name=best_category, rate=pct(category_rates.loc[best_category, "weighted_rate"])),
    t("audit_findings")[3].format(value=fmt(sales[["discount_rate", "loyalty_points"]].corr().iloc[0, 1], 3)),
]
st.subheader(t("recommendations"))
for priority, ((_, action, measure), finding) in enumerate(zip(t("recommendation_actions"), findings), 1):
    with st.expander(f"{t('priority')} {priority}: {action}", expanded=priority == 1):
        st.write(f"**{t('finding')}:** {finding}")
        st.write(f"**{t('action')}:** {action}")
        st.write(f"**{t('measure')}:** {measure}")
st.subheader(t("limitations"))
missing_stores = int(all_rows["store_name"].eq("Gerai tidak tercatat").sum())
for limitation, impact in t("limitation_items"):
    limitation = limitation.format(n=fmt(missing_stores if "store_name" in limitation else len(all_rows.loc[all_rows["transaction_date"].dt.to_period("M").eq(all_rows["transaction_date"].max().to_period("M"))]), 0))
    st.markdown(f"- **{limitation}** {impact}")
st.subheader(t("not_covered"))
st.write(t("not_covered_text"))
