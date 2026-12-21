import csv, sqlite3

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
cur = con.execute(open("questions/sql/q38.sql").read())
header, rows = [c[0] for c in cur.description], cur.fetchall()

totals = {}
for d, price, qty in con.execute("SELECT i.InvoiceDate, il.UnitPrice, il.Quantity FROM Invoice i JOIN InvoiceLine il USING (InvoiceId)"):
    totals[d[:4]] = totals.get(d[:4], 0) + price * qty
years = sorted(totals)

ok = [r[0] for r in rows] == years and all(abs(r[1] - totals[r[0]]) < 0.01 for r in rows)
ok = ok and rows[0][2] is None and all(
    abs(r[2] - 100 * (totals[r[0]] - totals[p]) / totals[p]) < 0.01 for p, r in zip(years, rows[1:]))

print(rows)
if ok:
    with open("questions/expected/q38.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([header] + rows)
print("MATCH" if ok else "MISMATCH")