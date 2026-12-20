import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q27.sql").read_text()).fetchall()  # Id, Customer, Spend2012

spend = {}
for cid, date, total in con.execute("SELECT CustomerId, InvoiceDate, Total FROM Invoice"):
    if date[:4] == "2012":
        spend[cid] = spend.get(cid, 0.0) + total

names = {cid: f"{fn} {ln}" for cid, fn, ln in con.execute("SELECT CustomerId, FirstName, LastName FROM Customer")}
expected = sorted(
    [(cid, names[cid], round(s, 2)) for cid, s in spend.items() if round(s, 2) > 10],
    key=lambda r: (-r[2], r[0]),
)

missed = con.execute("SELECT COUNT(*) FROM Invoice WHERE substr(InvoiceDate, 1, 10) = '2012-12-31'").fetchone()[0]
print("customers over 10:", len(rows))
print("invoices on 31 Dec 2012 (a BETWEEN ... '2012-12-31' filter would miss these):", missed)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()
