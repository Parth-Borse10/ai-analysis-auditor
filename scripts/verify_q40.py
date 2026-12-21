import csv, sqlite3

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
cur = con.execute(open("questions/sql/q40.sql").read())
header, rows = [c[0] for c in cur.description], cur.fetchall()

artists = {r[0] for r in con.execute("SELECT ArtistId FROM Artist")}
with_albums = {r[0] for r in con.execute("SELECT ArtistId FROM Album")}

ok = rows == [(len(artists - with_albums),)]
print(rows)
if ok:
    with open("questions/expected/q40.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([header] + rows)
print("MATCH" if ok else "MISMATCH")