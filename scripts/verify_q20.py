import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q20.sql").read_text()).fetchall()  # Id, Customer, GenresBought

# Independent check: collect the set of genres per customer in Python
genres = {}
for cid, gid in con.execute("""
    SELECT i.CustomerId, t.GenreId
    FROM Invoice i
    JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
    JOIN Track t ON t.TrackId = il.TrackId
"""):
    if gid is not None:
        genres.setdefault(cid, set()).add(gid)

names = {cid: f"{fn} {ln}" for cid, fn, ln in con.execute("SELECT CustomerId, FirstName, LastName FROM Customer")}
top = sorted(genres.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:5]
expected = [(cid, names[cid], len(s)) for cid, s in top]

for r in rows:
    print(r)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()