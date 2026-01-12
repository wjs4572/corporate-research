# cost_tracking.py
# (Optional) Cost tracking utilities for report generation
import os

def log_cost(unique_id: str, cost: float, log_path: str = "../logs/cost_log.txt"):
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"{unique_id}\t{cost}\n")


def get_costs(log_path: str = "../logs/cost_log.txt"):
    costs = {}
    try:
        with open(log_path, "r", encoding="utf-8") as f:
            for line in f:
                uid, cost = line.strip().split("\t")
                costs[uid] = float(cost)
    except FileNotFoundError:
        pass
    return costs
