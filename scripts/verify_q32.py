import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q32.sql").read_text()).fetchall()  # Quartile, Customers, Min, Max

totals = {}
for cid, total in con.execute("SELECT CustomerId, Total FROM Invoice"):
    totals[cid] = totals.get(cid, 0.0) + total
spent = {cid: round(v, 2) for cid, v in totals.items()}

ordered = sorted(spent.items(), key=lambda kv: (-kv[1], kv[0]))
base, extra = divmod(len(ordered), 4)
sizes = [base + 1 if i < extra else base for i in range(4)]

expected, start = [], 0
for q, size in enumerate(sizes, start=1):
    vals = [v for _, v in ordered[start:start + size]]
    expected.append((q, size, min(vals), max(vals)))
    start += size

for r in rows:
    print(r)
print("customers:", sum(r[1] for r in rows))
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()