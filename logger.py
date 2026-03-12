import datetime

def log_info(message):
    with open("reports/summary_reports/session.log", "a") as f:
        f.write(f"[{datetime.datetime.now()}] {message}\n")
