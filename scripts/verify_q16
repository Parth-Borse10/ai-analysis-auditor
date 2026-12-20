import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q16.sql").read_text()).fetchall()  # Country, Customer, TotalSpent

# Independent check: spend rebuilt from InvoiceLine, winner picked in Python
best = {}
for cid, name, country, spent in con.execute("""
    SELECT c.CustomerId, c.FirstName || ' ' || c.LastName, c.Country,
           SUM(il.UnitPrice * il.Quantity)
    FROM Customer c
    JOIN Invoice i ON i.CustomerId = c.CustomerId
    JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
    GROUP BY c.CustomerId ORDER BY c.CustomerId
"""):
    spent = round(spent, 2)
    if country not in best or spent > best[country][1]:  # strict > keeps lowest id on ties
        best[country] = (name, spent)

expected = sorted((country, name, spent) for country, (name, spent) in best.items())
print("rows:", len(rows), "| countries:", len(best))
print("check:", "MATCH" if sorted(rows) == expected else "MISMATCH")
con.close()