import json

report = {
    "total_orders": 3,
    "total_amount": 8000,
    "customers": [
        "Ada",
        "Bola",
        "Chidi"
    ]
}

with open("report.json", "w") as f:
    json.dump(report, f, indent=2)
print("Report saved to report.json")