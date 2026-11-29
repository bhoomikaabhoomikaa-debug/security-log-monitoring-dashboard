import pandas as pd

# Read security logs
logs = pd.read_csv("logs/security_logs.csv")

# Count total events
total_events = len(logs)

# Count successful logins
successful_logins = len(logs[logs["status"] == "success"])

# Count failed logins
failed_logins = len(logs[logs["status"] == "failed"])

# Display results
print("===== SECURITY LOG ANALYSIS =====")

print("Total Events:", total_events)

print("Successful Logins:", successful_logins)

print("Failed Logins:", failed_logins)
# Find failed login attempts
failed_events = logs[logs["status"] == "failed"]

# Count failures for each IP
ip_counts = failed_events["ip_address"].value_counts()

print("\n===== SUSPICIOUS IP ADDRESSES =====")

# Identify IPs with 3 or more failures
suspicious_ips = ip_counts[ip_counts >= 3]

print(suspicious_ips)
