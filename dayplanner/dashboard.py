from pathlib import Path
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

from utils.load_css import load_css

load_css()

# def load_css(css_file):
#     css_path = Path(__file__).parent / css_file

#     with open(css_path, "r") as f:
#         st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# load_css("dash.css")
st.set_page_config(layout="wide")
# user login nterface design



# page view design
side = st.sidebar.radio("Choose the page", ["Main","Home", "Progress", "Predict"])
if side == "Main":
    st.switch_page("pages\main.py")

elif side == "Home":
    st.switch_page("pages\home.py")

elif side == "Progress":
    st.switch_page("pages\progress.py")



# python -m streamlit run "C:\Users\ayush\OneDrive\Desktop\dayplanner\dashboard.py"