import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q25.sql").read_text()).fetchall()  # Genre, LongTracks

# Independent check: lengths per genre in Python, average per genre, count above it
lengths = {}
for gid, ms in con.execute("SELECT GenreId, Milliseconds FROM Track WHERE GenreId IS NOT NULL"):
    lengths.setdefault(gid, []).append(ms)

names = dict(con.execute("SELECT GenreId, Name FROM Genre"))
counts = {}
for gid, lst in lengths.items():
    avg = sum(lst) / len(lst)
    above = sum(1 for ms in lst if ms > avg)
    if above:
        counts[gid] = above

expected = sorted((names[g], n) for g, n in counts.items())
print("genres in result:", len(rows), "| genres in table:", len(lengths))
print("check:", "MATCH" if sorted(rows) == expected else "MISMATCH")
con.close()