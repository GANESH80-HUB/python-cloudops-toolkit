
import re
from pathlib import Path
from collections import Counter

# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "logs" / "application.log"

# Define the log entry pattern
LOG_PATTERN = re.compile(
    r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(INFO|WARNING|ERROR|CRITICAL) (.+)"
)

# Define incident severity
SEVERITY = {
    "INFO": "LOW",
    "WARNING": "MEDIUM",
    "ERROR": "HIGH",
    "CRITICAL": "CRITICAL"
}


def analyze_incidents():

    incidents = []
    error_messages = Counter()

    try:
        with open(LOG_FILE, "r") as file:

            for line_number, line in enumerate(file, start=1):

                cleaned_line = line.strip()

                if not cleaned_line:
                    continue

                match = LOG_PATTERN.match(cleaned_line)

                if not match:
                    print(f"Invalid log format at line {line_number}")
                    continue

                timestamp, level, message = match.groups()

                incident = {
                    "timestamp": timestamp,
                    "level": level,
                    "message": message,
                    "severity": SEVERITY[level]
                }

                incidents.append(incident)

                if level == "ERROR":
                    error_messages[message] += 1

        print("\n========== INCIDENT ANALYSIS ==========")

        for incident in incidents:
            if incident["level"] in ["WARNING", "ERROR", "CRITICAL"]:
                print(
                    f"[{incident['severity']}] "
                    f"{incident['timestamp']} | "
                    f"{incident['message']}"
                )

        print("\n========== REPEATED ERRORS ==========")

        repeated_found = False

        for message, count in error_messages.items():
            if count > 1:
                print(f"{message}: occurred {count} times")
                repeated_found = True

        if not repeated_found:
            print("No repeated errors found.")

        print("\nTotal log entries:", len(incidents))
        print("=======================================")

        return incidents

    except FileNotFoundError:
        print("Error: Application log file not found.")
        return []


if __name__ == "__main__":
    analyze_incidents()
