import csv, sqlite3

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
cur = con.execute(open("questions/sql/q37.sql").read())
header, rows = [c[0] for c in cur.description], cur.fetchall()

lengths = {}
for genre, ms in con.execute("SELECT g.Name, t.Milliseconds FROM Track t JOIN Genre g USING (GenreId)"):
    lengths.setdefault(genre, []).append(ms)
check = sorted(((g, sum(v) / len(v) / 60000) for g, v in lengths.items()), key=lambda x: -x[1])[:5]

print(rows)
if len(rows) == 5 and all(a[0] == b[0] and abs(a[1] - b[1]) < 0.01 for a, b in zip(rows, check)):
    with open("questions/expected/q37.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([header] + rows)
    print("MATCH")
else:
    print("MISMATCH", check)