import sqlite3
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent.parent
con = sqlite3.connect(root / "data" / "db" / "Chinook_Sqlite.sqlite")
rows = con.execute((root / "questions" / "sql" / "q13.sql").read_text()).fetchall()

spend = defaultdict(float)
for cid, total in con.execute("SELECT CustomerId, Total FROM Invoice"):
    spend[cid] += total
avg = sum(spend.values()) / len(spend)
expected = {cid: round(s, 2) for cid, s in spend.items() if s > avg}
got = {r[0]: r[2] for r in rows}

ok = set(got) == set(expected) and all(abs(got[c] - expected[c]) < 0.01 for c in got)
print("customers:", len(spend), "| average spend:", round(avg, 2), "| above average:", len(got))
print("MATCH" if ok else f"MISMATCH: only in query {set(got)-set(expected)}, only in check {set(expected)-set(got)}")