import csv
from collections import Counter

folder = "results/gemini-3.5-flash-lite"
mistakes = {"q16", "q22", "q34"}
unclear = {"q08", "q29", "q32"}

with open(f"{folder}/report.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

for r in rows:
    if r["verdict"] == "PASS":
        r["review"] = "correct"
    elif r["id"] in mistakes:
        r["review"] = "ai_mistake"
    elif r["id"] in unclear:
        r["review"] = "unclear_question"
    else:
        r["review"] = "correct_checker_strict"

with open(f"{folder}/final.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)

print(Counter(r["review"] for r in rows))