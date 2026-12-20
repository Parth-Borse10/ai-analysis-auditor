import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q29.sql").read_text()).fetchall()  # AlbumId, Title, Tracks

sold = {r[0] for r in con.execute("SELECT DISTINCT TrackId FROM InvoiceLine")}
albums = {}
for aid, tid in con.execute("SELECT AlbumId, TrackId FROM Track WHERE AlbumId IS NOT NULL"):
    albums.setdefault(aid, []).append(tid)

full = [(aid, len(ts)) for aid, ts in albums.items() if all(t in sold for t in ts)]
top = sorted(full, key=lambda x: (-x[1], x[0]))[:10]
titles = dict(con.execute("SELECT AlbumId, Title FROM Album"))
expected = [(aid, titles[aid], n) for aid, n in top]

print("albums fully sold:", len(full), "of", len(albums))
for r in rows:
    print(r)
print("check:", "MATCH" if rows == expected else "MISMATCH")
con.close()