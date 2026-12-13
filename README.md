
# Security Log Analyzer

## Project Overview
Security Log Analyzer is a beginner-friendly cybersecurity project developed using Python. It analyzes sample login logs to identify failed login attempts and detect repeated failures by individual users.

## Objectives
- Count total login records.
- Count successful and failed login attempts.
- Identify users with repeated failed logins.
- Generate a security analysis report.

## Technologies Used
- Python 3
- Kali Linux
- Linux Terminal
- Nano Text Editor

## Project Files
- `sample_logs.txt` - Contains sample login records.
- `analyzer.py` - Analyzes the login records.
- `security_report.txt` - Stores the analysis results.

## How It Works
1. Reads login records from a text file.
2. Checks each record for successful or failed login attempts.
3. Counts failed attempts for each user.
4. Flags users who reach the configured threshold of 3 failures.
5. Saves a summary and security alerts in a report file.

## How to Run
Run the following command in the project directory:

    python3 analyzer.py

To view the generated report:

    cat security_report.txt

## Expected Result
The program displays the total log entries, successful logins, failed logins, and failed attempts by user. It warns when a user has three or more failed login attempts.

## Learning Outcomes
- Python file handling
- Loops and conditional statements
- Dictionaries and Counter
- Basic login log analysis
- Generating text reports

## Limitations
This project analyzes sample log data and is intended for educational purposes. It does not monitor a live system or automatically block suspicious users.

## Author
Joenit J
