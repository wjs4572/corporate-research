# logging_utils.py
# Utility functions for application-level logging
import os
from typing import List

def log_app(unique_id: str, log_entries: List[str], log_path: str = "../logs/app_log.txt"):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as f:
        for entry in log_entries:
            f.write(f"{unique_id}\t{entry}\n")

def get_logs(unique_id: str, log_path: str = "../logs/app_log.txt") -> List[str]:
    logs = []
    try:
        with open(log_path, "r", encoding="utf-8") as f:
            for line in f:
                uid, entry = line.strip().split("\t", 1)
                if uid == unique_id:
                    logs.append(entry)
    except FileNotFoundError:
        pass
    return logs
