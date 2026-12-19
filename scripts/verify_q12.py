import sqlite3
from collections import defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent.parent
con = sqlite3.connect(root / "data" / "db" / "Chinook_Sqlite.sqlite")
rows = con.execute((root / "questions" / "sql" / "q12.sql").read_text()).fetchall()

genre_of = {}
tracks = defaultdict(int)
for tid, gid in con.execute("SELECT TrackId, GenreId FROM Track"):
    genre_of[tid] = gid
    tracks[gid] += 1
revenue = defaultdict(float)
for tid, price, qty in con.execute("SELECT TrackId, UnitPrice, Quantity FROM InvoiceLine"):
    revenue[genre_of[tid]] += price * qty

names = dict(con.execute("SELECT GenreId, Name FROM Genre"))
expected = {n: (tracks[g], round(revenue[g], 2)) for g, n in names.items()}
got = {r[0]: (r[1], r[2]) for r in rows}
bad = [n for n in expected if n not in got or got[n][0] != expected[n][0]
       or abs(got[n][1] - expected[n][1]) > 0.01]

print("genres:", len(got), "| tracks:", sum(v[0] for v in got.values()),
      "| revenue:", round(sum(v[1] for v in got.values()), 2))
print("MATCH" if not bad and len(got) == len(expected) else f"MISMATCH: {bad}")