import sqlite3
from collections import Counter
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q26.sql").read_text()).fetchall()  # Orders, Customers

per_customer = Counter(cid for (cid,) in con.execute("SELECT CustomerId FROM Invoice"))
expected = sorted(Counter(per_customer.values()).items())

for r in rows:
    print(r)
print("customers counted:", sum(r[1] for r in rows), "| customers with invoices:", len(per_customer))
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()