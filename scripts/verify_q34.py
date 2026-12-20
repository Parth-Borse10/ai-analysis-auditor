import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q34.sql").read_text()).fetchall()  # Year, Invoices

genres = {}
for inv, gid in con.execute("""
    SELECT il.InvoiceId, t.GenreId
    FROM InvoiceLine il JOIN Track t ON t.TrackId = il.TrackId
"""):
    if gid is not None:
        genres.setdefault(inv, set()).add(gid)

year_of = dict(con.execute("SELECT InvoiceId, substr(InvoiceDate, 1, 4) FROM Invoice"))
counts = {}
for inv, s in genres.items():
    if len(s) >= 3:
        counts[year_of[inv]] = counts.get(year_of[inv], 0) + 1
expected = sorted(counts.items())

for r in rows:
    print(r)
print("invoices with 3+ genres:", sum(r[1] for r in rows), "of", len(year_of))
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()