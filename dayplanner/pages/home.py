import streamlit as st
from utils.load_css import load_css

load_css()

st.set_page_config(layout="wide")

st.title("Tasks ")


if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "task_input" not in st.session_state:
    st.session_state.task_input = ""

def add_task():
    task = st.session_state.task_input.strip()
    if task:
        st.session_state.tasks.append(task)
        st.session_state.task_input = ""

st.text_input("Enter your task", key="task_input")
st.button("➕ Add Task", on_click=add_task)

st.subheader("Your Tasks")
for i, task in enumerate(st.session_state.tasks, start=1):
    st.write(f"{i}. {task}")
    task_comp = st.checkbox("Completed the task")
    if task_comp:
        st.success(f"the number of task completed today is {i}")
    st.markdown("---")