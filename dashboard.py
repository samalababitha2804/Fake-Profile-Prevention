import streamlit as st
import pandas as pd

def show_dashboard(df):

    st.subheader("📊 Dashboard Analytics")

    total_users = len(df)

    genuine = len(df[df["status"] == "GENUINE"])
    suspicious = len(df[df["status"] == "SUSPICIOUS"])
    fake = len(df[df["status"] == "FAKE"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Users", total_users)
    col2.metric("Genuine", genuine)
    col3.metric("Suspicious", suspicious)
    col4.metric("Fake", fake)

    chart_data = pd.DataFrame(
        {
            "Count": [genuine, suspicious, fake]
        },
        index=["GENUINE", "SUSPICIOUS", "FAKE"]
    )

    st.subheader("📈 Status Distribution")
    st.bar_chart(chart_data)

    st.subheader("📉 Reputation Scores")

    score_df = df[["email", "score"]].set_index("email")

    st.line_chart(score_df)