# `src/dashboard.py`


import json
from pathlib import Path

import pandas as pd
import streamlit as st

# Project configuration
BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_FILE = BASE_DIR / "reports" / "incidents.json"

st.set_page_config(
    page_title="CloudOps Monitoring Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("CloudOps Monitoring Dashboard")
st.caption("Infrastructure Log Analysis | Incident Monitoring | Reporting")

# Load incident data
if not REPORT_FILE.exists():
    st.error("Incident report not found. Run report_generator.py first.")
    st.stop()

with open(REPORT_FILE, "r") as file:
    incidents = json.load(file)

df = pd.DataFrame(incidents)

if df.empty:
    st.warning("No incident records available.")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date
df["hour"] = df["timestamp"].dt.strftime("%H:00")

# Sidebar filters
st.sidebar.title("Monitoring Controls")

min_date = df["date"].min()
max_date = df["date"].max()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

selected_severities = st.sidebar.multiselect(
    "Filter by Severity",
    options=sorted(df["severity"].unique()),
    default=sorted(df["severity"].unique())
)

selected_levels = st.sidebar.multiselect(
    "Filter by Log Level",
    options=sorted(df["level"].unique()),
    default=sorted(df["level"].unique())
)

search_text = st.sidebar.text_input("Search Incident Message")

# Apply filters
if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date = selected_dates[0] if isinstance(selected_dates, (tuple, list)) else selected_dates
    end_date = start_date

filtered_df = df[
    (df["date"] >= start_date) &
    (df["date"] <= end_date) &
    (df["severity"].isin(selected_severities)) &
    (df["level"].isin(selected_levels))
]

if search_text:
    filtered_df = filtered_df[
        filtered_df["message"].str.contains(
            search_text, case=False, na=False
        )
    ]

# Incident overview
st.subheader("Incident Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Log Entries", len(filtered_df))
col2.metric(
    "Errors",
    len(filtered_df[filtered_df["level"] == "ERROR"])
)
col3.metric(
    "Critical Incidents",
    len(filtered_df[filtered_df["level"] == "CRITICAL"])
)
col4.metric(
    "Warnings",
    len(filtered_df[filtered_df["level"] == "WARNING"])
)

st.divider()

# Critical incident alerts
st.subheader("Critical Incident Alerts")

critical_df = filtered_df[
    filtered_df["level"] == "CRITICAL"
]

if not critical_df.empty:
    st.error(f"Attention: {len(critical_df)} critical incident(s) detected!")

    st.dataframe(
        critical_df[["timestamp", "message", "severity"]],
        use_container_width=True,
        hide_index=True
    )
else:
    st.success("No critical incidents found in the selected period.")

st.divider()

# Severity distribution
st.subheader("Incident Severity Distribution")

severity_counts = filtered_df["severity"].value_counts()

if not severity_counts.empty:
    st.bar_chart(severity_counts)
else:
    st.info("No severity data available.")

# Recurring errors
st.subheader("Top Recurring Errors")

error_df = filtered_df[
    filtered_df["level"].isin(["ERROR", "CRITICAL"])
]

if not error_df.empty:
    frequent_errors = (
        error_df.groupby("message")
        .size()
        .reset_index(name="Occurrences")
        .sort_values(by="Occurrences", ascending=False)
    )

    st.bar_chart(
        frequent_errors.set_index("message")["Occurrences"]
    )

    st.dataframe(
        frequent_errors,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No errors found.")

st.divider()

# Hourly trend
st.subheader("Hourly Incident Trend")

if not filtered_df.empty:
    hourly_counts = filtered_df.groupby("hour").size().sort_index()
    st.line_chart(hourly_counts)
else:
    st.info("No hourly data available.")

# Daily trend
st.subheader("Daily Incident Trend")

if not filtered_df.empty:
    daily_counts = filtered_df.groupby("date").size().sort_index()
    st.bar_chart(daily_counts)
else:
    st.info("No daily data available.")

st.divider()

# Incident records
st.subheader("Complete Incident Records")

display_df = filtered_df.copy()

if not display_df.empty:
    display_df["timestamp"] = display_df["timestamp"].dt.strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    st.dataframe(
        display_df[
            ["timestamp", "level", "message", "severity"]
        ],
        use_container_width=True,
        hide_index=True
    )

    # Download reports
    st.subheader("Download Incident Reports")

    col1, col2 = st.columns(2)

    csv_data = display_df.to_csv(index=False).encode("utf-8")

    json_data = display_df.to_json(
        orient="records",
        indent=4
    ).encode("utf-8")

    with col1:
        st.download_button(
            label="Download CSV Report",
            data=csv_data,
            file_name="filtered_incidents.csv",
            mime="text/csv"
        )

    with col2:
        st.download_button(
            label="Download JSON Report",
            data=json_data,
            file_name="filtered_incidents.json",
            mime="application/json"
        )

else:
    st.warning("No records available to export.")

# Footer
st.divider()
st.caption("Python CloudOps Toolkit | Incident Analytics and Monitoring")

