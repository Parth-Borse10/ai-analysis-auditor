import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q24.sql").read_text()).fetchall()  # Country, Customers, With, Without

# Independent check: loop over customers and test for None in Python
agg = {}
for country, company in con.execute("SELECT Country, Company FROM Customer"):
    n, w = agg.get(country, (0, 0))
    agg[country] = (n + 1, w + (company is not None))

expected = sorted((c, n, w, n - w) for c, (n, w) in agg.items())
print("countries:", len(rows), "| customers:", sum(r[1] for r in rows),
      "| with company:", sum(r[2] for r in rows))
print("check:", "MATCH" if sorted(rows) == expected else "MISMATCH")
con.close()