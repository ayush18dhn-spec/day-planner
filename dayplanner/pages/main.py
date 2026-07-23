from pathlib import Path
import streamlit as st
import matplotlib.pyplot as plt

# def load_css(css_file):
#     css_path = Path(__file__).parent / css_file

#     with open(css_path, "r") as f:
#         st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# load_css("dash.css")
st.set_page_config(layout="wide")
# user login nterface design
from utils.load_css import load_css

load_css()

title = st.title("Microsoft To Do")
s2 = st.subheader("Enter your informations")
st.markdown("---")
st.session_state.name = st.text_input("Enter your name here")
st.session_state.dob = st.date_input("Enter your date of  birth")
st.session_state.gender = st.selectbox("Enter your gender ", ["Male", "Female", "Others"])
if st.session_state.name:
    info1 = st.success("Your account is created")
st.markdown("---")
s3 = st.subheader("Enter your contact information")
email = st.text_input("Enter your email")
phone = st.number_input("Enter your mobile number", value=None, placeholder="Enter mobile number")
info  = st.checkbox("Allow us to send notifications on the email")
if info:
    st.write("We will send all important messages on your email")
st.markdown("---")