import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q30.sql").read_text()).fetchall()  # CustomerId, Customer

genres = {}
for cid, genre in con.execute("""
    SELECT i.CustomerId, g.Name
    FROM Invoice i
    JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
    JOIN Track t ON t.TrackId = il.TrackId
    JOIN Genre g ON g.GenreId = t.GenreId
"""):
    genres.setdefault(cid, set()).add(genre)

names = {cid: f"{fn} {ln}" for cid, fn, ln in con.execute("SELECT CustomerId, FirstName, LastName FROM Customer")}
expected = sorted((cid, names[cid]) for cid, s in genres.items() if {"Jazz", "Metal"} <= s)

print("customers with both:", len(rows), "of", len(names))
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()