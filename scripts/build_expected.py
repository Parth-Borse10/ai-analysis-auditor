import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "db" / "Chinook_Sqlite.sqlite"

qid = sys.argv[1]  # e.g. q01
sql = (ROOT / "questions" / "sql" / f"{qid}.sql").read_text()

with sqlite3.connect(DB_PATH) as conn:
    cur = conn.execute(sql)
    headers = [d[0] for d in cur.description]
    rows = cur.fetchall()

out = ROOT / "questions" / "expected" / f"{qid}.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(rows)

print(f"Saved {len(rows)} rows to {out}")