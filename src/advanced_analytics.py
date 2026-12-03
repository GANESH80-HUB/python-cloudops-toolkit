from collections import Counter
from log_analyzer import analyze_incidents
from collections import defaultdict


def analyze_error_frequency(incidents):
    error_counts = Counter(
        incident["message"]
        for incident in incidents
        if incident["level"] in ["ERROR", "CRITICAL"]
    )

    print("\n========== ERROR FREQUENCY ANALYSIS ==========")

    if not error_counts:
        print("No errors found.")
        return

    for message, count in error_counts.most_common():
        print(f"{message}: {count} occurrence(s)")

    print("===============================================")
def analyze_severity_distribution(incidents):
    severity_counts = Counter(
        incident["severity"] for incident in incidents
    )

    print("\n========== SEVERITY DISTRIBUTION ==========")

    for severity, count in severity_counts.items():
        print(f"{severity}: {count} incident(s)")

    print("===========================================")
def analyze_incidents_by_hour(incidents):
    hourly_counts = defaultdict(int)

    for incident in incidents:
        hour = incident["timestamp"][11:13]
        hourly_counts[hour] += 1

    print("\n========== HOURLY INCIDENT ANALYSIS ==========")

    for hour, count in sorted(hourly_counts.items()):
        print(f"{hour}:00 - {count} log entries")

    print("==============================================")


if __name__ == "__main__":
    incidents = analyze_incidents()

    if incidents:
        analyze_error_frequency(incidents)
        analyze_severity_distribution(incidents)
        analyze_incidents_by_hour(incidents)