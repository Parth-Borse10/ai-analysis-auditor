import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q21.sql").read_text()).fetchall()  # Genre, Revenue, PctOfTotal

# Independent check: revenue per genre and the grand total in Python
rev = {}
for genre, price, qty in con.execute("""
    SELECT g.Name, il.UnitPrice, il.Quantity
    FROM InvoiceLine il
    JOIN Track t ON t.TrackId = il.TrackId
    JOIN Genre g ON g.GenreId = t.GenreId
"""):
    rev[genre] = rev.get(genre, 0.0) + price * qty
total = sum(rev.values())

ok = len(rows) == len(rev) and all(
    abs(r - rev[g]) < 0.01 and abs(p - 100 * rev[g] / total) < 0.01 for g, r, p in rows
)
pct_sum = round(sum(r[2] for r in rows), 2)
print("genres:", len(rows), "| grand total:", round(total, 2))
print("per-genre check:", "MATCH" if ok else "MISMATCH")
print("percentages sum to ~100:", pct_sum, "MATCH" if abs(pct_sum - 100) < 0.1 else "MISMATCH")
con.close()