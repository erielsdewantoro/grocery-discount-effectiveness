import streamlit as st

from common import T, language, load_data

st.set_page_config(page_title=T[st.session_state.get("language", "ID")]["short_title"], layout="wide")
st.session_state.setdefault("language", "ID")
st.sidebar.radio("Bahasa / Language", ["ID", "EN"], key="language", horizontal=True)
lang = language()
st.sidebar.title(T[lang]["short_title"])
try:
    load_data()
except (OSError, ValueError, KeyError) as error:
    st.error(f"{T[lang]['data_error']} ({error})")
    st.stop()
pages = [
    st.Page("views/home.py", title=T[lang]["home"], url_path="home", default=True),
    st.Page("views/sales.py", title=T[lang]["sales_page"], url_path="sales"),
    st.Page("views/customers.py", title=T[lang]["customers_page"], url_path="customers"),
    st.Page("views/audit.py", title=T[lang]["audit_page"], url_path="audit"),
    st.Page("views/recommendations.py", title=T[lang]["recommendations_page"], url_path="recommendations"),
    st.Page("views/about.py", title=T[lang]["about_page"], url_path="about"),
]
st.navigation(pages).run()
