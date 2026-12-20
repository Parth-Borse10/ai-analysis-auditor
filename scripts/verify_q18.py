import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q18.sql").read_text()).fetchall()  # Genre, UnsoldTracks

# Independent check: set of sold tracks, then count unsold per genre in Python
sold = {r[0] for r in con.execute("SELECT DISTINCT TrackId FROM InvoiceLine")}
names = dict(con.execute("SELECT GenreId, Name FROM Genre"))
counts = {}
for tid, gid in con.execute("SELECT TrackId, GenreId FROM Track"):
    if tid not in sold:
        counts[gid] = counts.get(gid, 0) + 1

expected = sorted((names.get(g, "NO GENRE"), n) for g, n in counts.items())
print("genres:", len(rows), "| unsold tracks (SQL):", sum(r[1] for r in rows),
      "| unsold tracks (Python):", sum(counts.values()))
print("check:", "MATCH" if sorted(rows) == expected else "MISMATCH")
con.close()