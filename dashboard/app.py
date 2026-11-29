import streamlit as st
import pandas as pd

# Dashboard configuration
st.set_page_config(
    page_title="Security Monitoring Dashboard",
    page_icon="🔐",
    layout="wide"
)

# Dashboard title
st.title("🔐 Security Log Monitoring & Threat Detection")
st.write("Real-time style security event analysis")

# Read security logs
logs = pd.read_csv("logs/security_logs.csv")

# Filter login events
login_data = logs[logs["activity"] == "login"]

# Calculate statistics
total_events = len(logs)

successful_logins = len(
    login_data[login_data["status"] == "success"]
)

failed_logins = len(
    login_data[login_data["status"] == "failed"]
)

# Identify failed login attempts
failed_events = login_data[
    login_data["status"] == "failed"
]

# Count failures by IP
ip_counts = failed_events["ip_address"].value_counts()

# Detection threshold
suspicious_ips = ip_counts[ip_counts >= 3]

# Dashboard metrics
st.subheader("Security Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Events", total_events)

col2.metric("Successful Logins", successful_logins)

col3.metric("Failed Logins", failed_logins)

# Security alerts
st.subheader("🚨 Security Alerts")

if not suspicious_ips.empty:

    for ip, count in suspicious_ips.items():

        st.error(
            f"HIGH ALERT: IP {ip} generated {count} failed login attempts!"
        )

else:

    st.success("No suspicious login activity detected.")

# Suspicious IP table
st.subheader("Suspicious IP Addresses")

if not suspicious_ips.empty:

    alert_data = suspicious_ips.reset_index()

    alert_data.columns = [
        "IP Address",
        "Failed Attempts"
    ]

    st.dataframe(alert_data, use_container_width=True)

else:

    st.info("No suspicious IP addresses found.")

# Login activity graph
st.subheader("Login Activity Analysis")

login_counts = login_data["status"].value_counts()

st.bar_chart(login_counts)

# Complete security logs
st.subheader("All Security Events")

st.dataframe(logs, use_container_width=True)
# Security Log Search and Filters

st.subheader("🔎 Search Security Events")

# Username search
username_search = st.text_input("Search Username")

# IP address search
ip_search = st.text_input("Search IP Address")

# Status filter
status_filter = st.selectbox(
    "Select Login Status",
    ["All", "success", "failed"]
)

# Create filtered data
filtered_logs = logs.copy()

# Filter username
if username_search:
    filtered_logs = filtered_logs[
        filtered_logs["username"].str.contains(
            username_search,
            case=False,
            na=False
        )
    ]

# Filter IP
if ip_search:
    filtered_logs = filtered_logs[
        filtered_logs["ip_address"].str.contains(
            ip_search,
            na=False
        )
    ]

# Filter status
if status_filter != "All":
    filtered_logs = filtered_logs[
        filtered_logs["status"] == status_filter
    ]

# Display results
st.write("Filtered Security Events")

st.dataframe(filtered_logs, use_container_width=True)

st.write("Total Matching Events:", len(filtered_logs))
# Security Report Generation

st.subheader("📄 Download Security Reports")

# Download complete security logs
csv_logs = logs.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download All Security Logs",
    data=csv_logs,
    file_name="security_logs_report.csv",
    mime="text/csv"
)

# Download failed login attempts
failed_csv = failed_events.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Failed Login Report",
    data=failed_csv,
    file_name="failed_login_report.csv",
    mime="text/csv"
)

# Download suspicious IP report
if not suspicious_ips.empty:

    alert_data = suspicious_ips.reset_index()

    alert_data.columns = [
        "IP Address",
        "Failed Attempts"
    ]

    alert_csv = alert_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Suspicious IP Report",
        data=alert_csv,
        file_name="suspicious_ip_report.csv",
        mime="text/csv"
    )

else:

    st.info("No suspicious IP report available.")
