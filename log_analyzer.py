import re
from collections import Counter

LOG_FILE = "sample_auth.log"
ALERT_THRESHOLD = 3


def analyze_logs(file_path):
    failed_ips = []
    ip_pattern = re.compile(r"Failed password.*from (\d+\.\d+\.\d+\.\d+)")

    try:
        with open(file_path, "r") as file:
            for line in file:
                match = ip_pattern.search(line)
                if match:
                    failed_ips.append(match.group(1))
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
        return

    ip_counts = Counter(failed_ips)

    print("=== Security Log Analysis Report ===")
    print(f"Total failed login attempts: {len(failed_ips)}\n")

    for ip, count in ip_counts.items():
        status = (
            "ALERT: Potential Brute-Force"
            if count >= ALERT_THRESHOLD
            else "Normal"
        )
        print(f"IP Address: {ip:<16} | Failed Attempts: {count} | {status}")


if __name__ == "__main__":
    analyze_logs(LOG_FILE)
