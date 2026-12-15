from pathlib import Path

import streamlit as st
from streamlit.components.v1 import html


st.set_page_config(
    page_title="Binance Futures Data",
    page_icon="B",
    layout="wide",
)

html_path = Path(__file__).with_name("index.html")
html(html_path.read_text(encoding="utf-8"), height=900, scrolling=True)
