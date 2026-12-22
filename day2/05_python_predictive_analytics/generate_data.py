# Reproducible fictional service desk data, for training only.
import csv
import math
import random
from pathlib import Path


def generate_tickets(count=500, seed=42):
    rng = random.Random(seed)
    rows = []
    for ticket_id in range(1, count + 1):
        priority = rng.choice(("low", "medium", "high"))
        category = rng.choice(("application", "access", "hardware"))
        backlog = rng.randint(0, 60)
        open_tickets = rng.randint(1, 30)
        score = (
            -2.7
            + {"low": 0.0, "medium": 0.5, "high": 1.0}[priority]
            + {"application": 0.4, "access": 0.0, "hardware": 0.2}[category]
            + 0.035 * backlog
            + 0.045 * open_tickets
        )
        probability = 1 / (1 + math.exp(-score))
        rows.append({
            "ticket_id": ticket_id,
            "priority": priority,
            "category": category,
            "backlog_count": backlog,
            "open_tickets": open_tickets,
            "sla_breached": int(rng.random() < probability),
        })
    return rows


def save_tickets(path, count=500, seed=42):
    rows = generate_tickets(count, seed)
    fields = ["ticket_id", "priority", "category", "backlog_count",
              "open_tickets", "sla_breached"]
    with Path(path).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


if __name__ == "__main__":
    destination = Path(__file__).with_name("tickets.csv")
    print(f"Generated {save_tickets(destination)} synthetic tickets")
