import streamlit as st
from config import APP_TITLE
from frontend.dashboard import render_dashboard

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded",
)
render_dashboard()
