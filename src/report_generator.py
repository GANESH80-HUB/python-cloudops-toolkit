import csv
import json
from pathlib import Path
from collections import Counter
from log_analyzer import analyze_incidents

BASE_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)


def generate_csv(incidents):
    file_path = REPORT_DIR / "incidents.csv"

    if not incidents:
        print("No incidents available for CSV report.")
        return

    with open(file_path, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["timestamp", "level", "message", "severity"]
        )
        writer.writeheader()
        writer.writerows(incidents)

    print(f"CSV report generated: {file_path}")


def generate_json(incidents):
    file_path = REPORT_DIR / "incidents.json"

    with open(file_path, "w") as file:
        json.dump(incidents, file, indent=4)

    print(f"JSON report generated: {file_path}")


def generate_summary(incidents):
    file_path = REPORT_DIR / "incident_summary.json"

    level_counts = Counter(
        incident["level"] for incident in incidents
    )

    error_counts = Counter(
        incident["message"]
        for incident in incidents
        if incident["level"] == "ERROR"
    )

    repeated_errors = {
        message: count
        for message, count in error_counts.items()
        if count > 1
    }

    summary = {
        "total_log_entries": len(incidents),
        "log_level_counts": dict(level_counts),
        "repeated_errors": repeated_errors
    }

    with open(file_path, "w") as file:
        json.dump(summary, file, indent=4)

    print(f"Summary report generated: {file_path}")


if __name__ == "__main__":
    incidents = analyze_incidents()

    if incidents:
        generate_csv(incidents)
        generate_json(incidents)
        generate_summary(incidents)