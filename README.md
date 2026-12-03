# Python CloudOps Toolkit

**A Python-based Cloud Operations toolkit for log analysis, incident detection, automated reporting, and monitoring dashboards.**

## Overview

Python CloudOps Toolkit is a lightweight log analysis and incident monitoring project designed to simplify application log monitoring and incident identification.

It analyzes application logs, identifies errors and critical events, classifies incidents based on severity, detects recurring failures, and generates structured reports in CSV and JSON formats.

The project also includes an interactive Streamlit dashboard that provides visual insights into log activity, incident severity, recurring errors, and incident trends over time.

## Key Features

- **Log Analysis:** Parses application logs and identifies INFO, WARNING, ERROR, and CRITICAL events.
- **Severity Classification:** Categorizes incidents into LOW, MEDIUM, HIGH, and CRITICAL severity levels.
- **Error Frequency Analysis:** Identifies recurring errors and frequently occurring failures.
- **Automated Report Generation:** Generates incident reports in CSV and JSON formats.
- **Incident Analytics:** Analyzes severity distribution, error frequency, and hourly incident patterns.
- **Interactive Dashboard:** Visualizes incident metrics, severity distribution, recurring errors, and daily/hourly trends.
- **Incident Filtering:** Filter records by date, severity, log level, and search keywords.
- **Report Export:** Download filtered incident data in CSV and JSON formats.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing and analysis |
| Streamlit | Interactive monitoring dashboard |
| Matplotlib / Streamlit charts | Data visualization |
| CSV and JSON | Incident report generation |
| Regular Expressions | Log parsing |
| Git and GitHub | Version control |

## Project Structure

```text
python-cloudops-toolkit/
│
├── logs/
│   └── application.log
│
├── reports/
│   ├── incidents.csv
│   ├── incidents.json
│   └── incident_summary.json
│
├── src/
│   ├── main.py
│   ├── log_analyzer.py
│   ├── report_generator.py
│   ├── advanced_analytics.py
│   └── dashboard.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/GANESH80-HUB/python-cloudops-toolkit.git
```

### 2. Navigate to the Project Directory

```bash
cd python-cloudops-toolkit
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Run Log Analysis

```bash
python src/main.py
```

### Generate Incident Reports

```bash
python src/report_generator.py
```

Generated reports are stored in the `reports/` directory:

- `incidents.csv`
- `incidents.json`
- `incident_summary.json`

### Run Advanced Analytics

```bash
python src/advanced_analytics.py
```

### Launch the Monitoring Dashboard

```bash
streamlit run src/dashboard.py
```

The dashboard opens in your browser and provides an interactive view of application logs and detected incidents.

## Dashboard Capabilities

The Streamlit dashboard provides:

- Total log entries and incident metrics.
- Critical incident alerts.
- Severity distribution visualization.
- Frequently occurring errors.
- Hourly incident trends.
- Daily incident trends.
- Searchable and filterable incident records.
- CSV and JSON export options.

## Sample Log Data

The project includes a sample application log dataset containing 40 log entries across multiple dates.

It includes different log levels and simulated application issues such as:

- Database connection failures.
- Database timeouts.
- API gateway request failures.
- Authentication service failures.
- Memory and CPU warnings.
- Disk utilization warnings.

The sample dataset is intended for demonstration and testing.

## Learning Outcomes

Through this project, I gained practical experience in:

- Python-based automation and log processing.
- Application incident identification and severity classification.
- Data analysis and visualization.
- Structured report generation.
- Building interactive monitoring dashboards.
- Organizing Python applications into modular components.

## Future Enhancements

- Integration with AWS CloudWatch for centralized log monitoring.
- Automated email or SNS incident notifications.
- Real-time log monitoring.
- Historical incident tracking and analytics.
- Integration with additional monitoring and alerting systems.

## Author

**Ganesh**

GitHub: [GANESH80-HUB](https://github.com/GANESH80-HUB)

---

*Built as a hands-on project to explore Python automation and Cloud Operations workflows.*