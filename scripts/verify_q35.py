import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q35.sql").read_text()).fetchall()  # FirstLetter, Tracks

counts = {}
for (name,) in con.execute("SELECT Name FROM Track"):
    if name and name[0].isascii() and name[0].isalpha():
        letter = name[0].upper()
        counts[letter] = counts.get(letter, 0) + 1

expected = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:5]

for r in rows:
    print(r)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()