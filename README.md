# Security Log Analyzer

## What It Does
A Python script that parses Linux SSH authentication logs (`sample_auth.log`), counts failed login attempts by IP address, and flags potential brute-force attacks once an IP exceeds the alert threshold.

## Tools & Concepts Used
* **Python 3** (`re` for regular expressions, `collections.Counter` for log aggregation)
* **Linux Log Analysis** (SSH authentication logs)

## How to Run
1. Keep `log_analyzer.py` and `sample_auth.log` in the same directory.
2. Run the script from your terminal:
   ```bash
   python log_analyzer.py
   ```
