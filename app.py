import streamlit as st

from ui.home import show_home_page
from ui.database_page import show_database_page


st.set_page_config(
    page_title="Sentinels of Truth",
    layout="wide"
)


page = st.sidebar.selectbox(
    "Select Page",
    [
        "Home",
        "Ground Truth Database"
    ]
)


if page == "Home":

    show_home_page()

else:

    show_database_page()