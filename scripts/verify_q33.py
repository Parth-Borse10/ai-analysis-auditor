import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q33.sql").read_text()).fetchall()  # Genre, LoveTracks

counts = {}
for name, genre in con.execute("""
    SELECT t.Name, g.Name
    FROM Track t JOIN Genre g ON g.GenreId = t.GenreId
"""):
    if "love" in name.lower():
        counts[genre] = counts.get(genre, 0) + 1

expected = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:5]

for r in rows:
    print(r)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()