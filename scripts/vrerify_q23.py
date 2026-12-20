import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q23.sql").read_text()).fetchall()  # Id, Name, Tracks, Minutes

# Independent check: count tracks and add up milliseconds per playlist in Python
agg = {}
for pid, ms in con.execute("""
    SELECT pt.PlaylistId, t.Milliseconds
    FROM PlaylistTrack pt JOIN Track t ON t.TrackId = pt.TrackId
"""):
    n, total = agg.get(pid, (0, 0))
    agg[pid] = (n + 1, total + ms)

names = dict(con.execute("SELECT PlaylistId, Name FROM Playlist"))
top = sorted(agg.items(), key=lambda kv: (-kv[1][0], kv[0]))[:5]
expected = [(pid, names[pid], n, ms / 60000) for pid, (n, ms) in top]

ok = len(rows) == len(expected) and all(
    r[0] == e[0] and r[1] == e[1] and r[2] == e[2] and abs(r[3] - e[3]) < 0.11
    for r, e in zip(rows, expected)
)
for r in rows:
    print(r)
print("check:", "MATCH" if ok else "MISMATCH")
con.close()