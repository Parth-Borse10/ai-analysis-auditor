import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q28.sql").read_text()).fetchall()  # Kind, TrackId, Name, Milliseconds

tracks = con.execute("SELECT TrackId, Name, Milliseconds FROM Track").fetchall()
longest = min(tracks, key=lambda r: (-r[2], r[0]))
shortest = min(tracks, key=lambda r: (r[2], r[0]))
expected = [("Longest",) + longest, ("Shortest",) + shortest]

for r in rows:
    print(r)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()