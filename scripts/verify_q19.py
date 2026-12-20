import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q19.sql").read_text()).fetchall()  # Year, Standard, Premium, Total

# Independent check: loop over every invoice line and add up by hand
exp = {}
for year, price, qty in con.execute("""
    SELECT strftime('%Y', i.InvoiceDate), il.UnitPrice, il.Quantity
    FROM InvoiceLine il JOIN Invoice i ON i.InvoiceId = il.InvoiceId
"""):
    std, prem = exp.setdefault(year, [0.0, 0.0])
    exp[year][0 if price < 1 else 1] += price * qty

ok = len(rows) == len(exp) and all(
    abs(s - exp[y][0]) < 0.01 and abs(p - exp[y][1]) < 0.01 and abs(t - (s + p)) < 0.01
    for y, s, p, t in rows
)
grand = round(sum(r[3] for r in rows), 2)
print("years:", len(rows), "| grand total:", grand)
print("grand total check:", "MATCH" if grand == 2328.6 else "MISMATCH")
print("per-year check:", "MATCH" if ok else "MISMATCH")
con.close()