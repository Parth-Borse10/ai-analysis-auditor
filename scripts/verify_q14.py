import sqlite3
from pathlib import Path

DB = Path("data/db/Chinook_Sqlite.sqlite")
SQL = Path("questions/sql/q14.sql").read_text()

con = sqlite3.connect(DB)
rows = con.execute(SQL).fetchall()  # (Month, Revenue, PrevRevenue, Change)

# Independent check: monthly revenue rebuilt from InvoiceLine, not Invoice.Total
indep = dict(con.execute("""
    SELECT strftime('%Y-%m', i.InvoiceDate), ROUND(SUM(il.UnitPrice * il.Quantity), 2)
    FROM InvoiceLine il JOIN Invoice i ON i.InvoiceId = il.InvoiceId
    GROUP BY 1
""").fetchall())

total = round(sum(r[1] for r in rows), 2)
print("months:", len(rows), "| total:", total)
print("total check:", "MATCH" if total == 2328.6 else "MISMATCH")
print("per-month check:", "MATCH" if all(abs(indep[m] - rev) < 0.01 for m, rev, _, _ in rows) else "MISMATCH")
print("first row (NULLs expected):", rows[0])
print("last row:", rows[-1])

# LAG check: each PrevRevenue must equal the previous row's Revenue
lag_ok = all(rows[i][2] == rows[i - 1][1] for i in range(1, len(rows)))
print("LAG check:", "MATCH" if lag_ok else "MISMATCH")
con.close()