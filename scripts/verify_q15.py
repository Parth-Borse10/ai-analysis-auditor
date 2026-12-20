import sqlite3
from pathlib import Path

DB = Path("data/db/Chinook_Sqlite.sqlite")
SQL = Path("questions/sql/q15.sql").read_text()

con = sqlite3.connect(DB)
rows = con.execute(SQL).fetchall()  # (Month, Revenue, CumulativeRevenue)

# Independent check: monthly revenue from InvoiceLine, running total built in Python
indep = con.execute("""
    SELECT strftime('%Y-%m', i.InvoiceDate), SUM(il.UnitPrice * il.Quantity)
    FROM InvoiceLine il JOIN Invoice i ON i.InvoiceId = il.InvoiceId
    GROUP BY 1 ORDER BY 1
""").fetchall()

running, ok = 0.0, len(rows) == len(indep)
for (month, _, cum), (imonth, irev) in zip(rows, indep):
    running += irev
    ok = ok and month == imonth and abs(cum - running) < 0.01

print("months:", len(rows))
print("last row:", rows[-1])
print("last = 2328.6:", "MATCH" if rows[-1][2] == 2328.6 else "MISMATCH")
print("running total check:", "MATCH" if ok else "MISMATCH")
con.close()