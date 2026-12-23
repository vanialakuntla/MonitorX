import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import os
from streamlit_autorefresh import st_autorefresh
st_autorefresh(interval=5000, key="system_monitor_refresh")


DB_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "system_monitor.db"
)

st.set_page_config(
    page_title="System Monitor",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Real-Time System Monitoring Tool")
st.write("Monitor your system performance and usage history.")

if st.button("Refresh Data"):
    st.rerun()

connection = sqlite3.connect(DB_NAME)

df = pd.read_sql_query(
    "SELECT * FROM system_logs ORDER BY id DESC",
    connection
)

connection.close()

if not df.empty:

    latest = df.iloc[0]

    st.subheader("Current System Status")

    col1, col2, col3 = st.columns(3)

    col1.metric("CPU Usage", f"{latest['cpu_usage']}%")
    col2.metric("RAM Usage", f"{latest['ram_usage']}%")
    col3.metric("Disk Usage", f"{latest['disk_usage']}%")

    st.subheader("System Usage History")

    fig = px.line(
        df,
        x="timestamp",
        y="cpu_usage",
        title="CPU Usage History",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.line(
        df,
        x="timestamp",
        y="ram_usage",
        title="RAM Usage History",
        markers=True
    )

    st.plotly_chart(fig2, use_container_width=True)

    fig3 = px.line(
        df,
        x="timestamp",
        y="disk_usage",
        title="Disk Usage History",
        markers=True
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Saved System Records")
    st.dataframe(df, use_container_width=True)



    st.subheader("Download System Report")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
    label="Download CSV Report",
    data=csv,
    file_name="system_monitor_report.csv",
    mime="text/csv"
)


else:
    st.warning("No system data available. Run monitor.py first.")


