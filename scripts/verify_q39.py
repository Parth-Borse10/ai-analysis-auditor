import csv, sqlite3

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
cur = con.execute(open("questions/sql/q39.sql").read())
header, rows = [c[0] for c in cur.description], cur.fetchall()

sales = {}
for album, price, qty in con.execute("SELECT t.AlbumId, il.UnitPrice, il.Quantity FROM InvoiceLine il JOIN Track t USING (TrackId)"):
    sales[album] = sales.get(album, 0) + price * qty
check = sorted(((a, round(v, 2)) for a, v in sales.items()), key=lambda x: (-x[1], x[0]))[:5]

ok = [(r[0], r[2]) for r in rows] == check
print(rows)
if ok:
    with open("questions/expected/q39.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([header] + rows)
print("MATCH" if ok else "MISMATCH")