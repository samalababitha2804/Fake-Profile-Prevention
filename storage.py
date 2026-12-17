import streamlit as st

if "users" not in st.session_state:
    st.session_state.users = []

if "alerts" not in st.session_state:
    st.session_state.alerts = []