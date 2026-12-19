import sqlite3
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent.parent
con = sqlite3.connect(root / "data" / "db" / "Chinook_Sqlite.sqlite")
rows = con.execute((root / "questions" / "sql" / "q11.sql").read_text()).fetchall()

country = dict(con.execute("SELECT CustomerId, Country FROM Customer"))
spend = defaultdict(float)
for cid, total in con.execute("SELECT CustomerId, Total FROM Invoice"):
    spend[cid] += total
groups = defaultdict(list)
for cid, s in spend.items():
    groups[country[cid]].append(s)

expected = {c: (len(v), round(sum(v) / len(v), 2)) for c, v in groups.items()}
got = {r[0]: (r[1], r[2]) for r in rows}
bad = [c for c in expected if c not in got or got[c][0] != expected[c][0]
       or abs(got[c][1] - expected[c][1]) > 0.01]
print("countries:", len(got), "| customers:", sum(v[0] for v in got.values()))
print("MATCH" if not bad and len(got) == len(expected) else f"MISMATCH: {bad}")