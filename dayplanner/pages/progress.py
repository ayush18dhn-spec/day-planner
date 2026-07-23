from pathlib import Path
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

# def load_css(css_file):
#     css_path = Path(__file__).parent / css_file

#     with open(css_path, "r") as f:
#         st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# load_css("dash.css")
from utils.load_css import load_css

load_css()
st.set_page_config(layout="wide")

title = st.title("Your Progress Area")
s1 = st.subheader("Enter your daily routine time ")

allow = st.checkbox("Allow website to give you predictions based on your daily input data")
if allow:
    st.success("We will now track your activities")

date = st.date_input("Enter today's date")

col1, col2 = st.columns(2)
with col1:
    st.session_state.workout = st.slider("💪💪 Enter today's workout time", 1,10,2)
    st.write("The workout time is :", st.session_state.workout)
    st.session_state.screen_time = st.slider("📱📱 Enter today's screen time", 1,18,5)
    st.write("The screen time is :", st.session_state.screen_time)
    st.session_state.energy = st.slider("⚡⚡ Enter today's energy level", 1,5,2)
    st.write("The energy level is :", st.session_state.energy)

with col2:
    st.session_state.study = st.slider("📃📃 Enter today's study time", 1,10,2)
    st.write("The study time is :", st.session_state.study)
    st.session_state.stress = st.slider("😧😧 Enter today's stress time", 1,5,2)
    st.write("The stress time is :", st.session_state.stress)
    st.session_state.work = st.slider("😃😃 Enter today's working hours", 1,10,2)
    st.write("The working hours is :",st.session_state.work)   

write = st.text_area("Enter your daily summary ")
if write:
    st.write("Very well done",st.session_state.name )