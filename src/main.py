
from pathlib import Path

# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the application log file
LOG_FILE = BASE_DIR / "logs" / "application.log"


def analyze_logs():

    log_counts = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0,
        "CRITICAL": 0
    }

    try:
        with open(LOG_FILE, "r") as file:

            for line in file:
                for level in log_counts:

                    if f" {level} " in line:
                        log_counts[level] += 1

        print("\n========== CLOUDOPS LOG ANALYSIS ==========")

        for level, count in log_counts.items():
            print(f"{level}: {count}")

        print("============================================")

    except FileNotFoundError:
        print("Error: Application log file not found.")


if __name__ == "__main__":
    analyze_logs()
