import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q22.sql").read_text()).fetchall()  # Year, NewCustomers

# Independent check: walk invoices oldest-first and remember each customer's first date
first = {}
for cid, date in con.execute("SELECT CustomerId, InvoiceDate FROM Invoice ORDER BY InvoiceDate"):
    first.setdefault(cid, date)

exp = {}
for date in first.values():
    exp[date[:4]] = exp.get(date[:4], 0) + 1
expected = sorted(exp.items())

print("years:", len(rows), "| customers counted:", sum(r[1] for r in rows),
      "| customers with invoices:", len(first))
for r in rows:
    print(r)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()