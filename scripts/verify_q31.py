import sqlite3
from datetime import date
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q31.sql").read_text()).fetchall()  # Id, First, Last, Days

dates = {}
for cid, d in con.execute("SELECT CustomerId, InvoiceDate FROM Invoice"):
    dates.setdefault(cid, []).append(d[:10])

spans = []
for cid, ds in dates.items():
    first, last = min(ds), max(ds)
    days = (date.fromisoformat(last) - date.fromisoformat(first)).days
    spans.append((cid, first, last, days))

expected = sorted(spans, key=lambda r: (-r[3], r[0]))[:5]
for r in rows:
    print(r)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()