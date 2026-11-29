Security Log Monitoring and Threat Detection Dashboard
1. Project Overview

This project is a beginner-friendly cybersecurity monitoring application developed using Python, Pandas and Streamlit.

It analyzes security logs, detects suspicious login activities, identifies IP addresses with repeated failed login attempts and displays security alerts through an interactive dashboard.

2. Objectives
Monitor user login activities.
Identify successful and failed login attempts.
Detect suspicious IP addresses.
Identify potential brute-force login patterns.
Generate security alerts.
Provide downloadable security reports.
3. Technologies Used
Technology	Purpose
Python	Programming language
Pandas	Security log analysis
Streamlit	Interactive dashboard
Matplotlib	Data visualization
CSV	Security log storage
4. Project Architecture
text
       Security Log File (CSV)
                |
                v
          Python Program
                |
                v
          Pandas Analysis
                |
                v
        Threat Detection Rules
                |
                v
          Security Alerts
                |
                v
        Streamlit Dashboard
                |
                v
        Security Monitoring

5. Features
Security log collection using CSV files.
Successful and failed login analysis.
Suspicious IP address identification.
Basic brute-force activity detection.
Automatic security alerts.
Username and IP address search.
Login status filtering.
Interactive login activity graphs.
Downloadable security reports.
6. Detection Rule

The application flags an IP address when it generates three or more failed login attempts.

This is a basic detection rule intended to identify activity for further investigation.

7. Installation

Clone the repository:

bash
git clone YOUR_GITHUB_REPOSITORY_URL


Enter the project:

bash
cd security-dashboard


Create a virtual environment:

bash
python3 -m venv venv


Activate it:

bash
source venv/bin/activate


Install dependencies:

bash
pip install -r requirements.txt


Run the dashboard:

bash
streamlit run dashboard/app.py


Open:

text
http://localhost:8501

8. Project Structure
text
security-dashboard/
│
├── analysis/
│   └── analyze_logs.py
│
├── dashboard/
│   └── app.py
│
├── logs/
│   └── security_logs.csv
│
├── screenshots/
│
├── requirements.txt
├── README.md
└── .gitignore

9. Future Improvements
Integrate Elasticsearch and Kibana.
Analyze real Linux authentication logs.
Add email security notifications.
Implement more advanced threat detection rules.
Support real-time log monitoring.
10. Disclaimer

This project is developed for educational purposes using sample security logs. Its detection rules are basic indicators and do not independently establish that an attack has occurred.
