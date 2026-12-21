import csv, sqlite3

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
cur = con.execute(open("questions/sql/q36.sql").read())
header, rows = [c[0] for c in cur.description], cur.fetchall()

cutoff = con.execute("SELECT date(MAX(InvoiceDate), '-6 months') FROM Invoice").fetchone()[0]
last = {}
for cid, d in con.execute("SELECT CustomerId, InvoiceDate FROM Invoice"):
    last[cid] = max(last.get(cid, ""), d[:10])
check = sorted((d, cid) for cid, d in last.items() if d < cutoff)

print(len(rows), "inactive customers, cutoff", cutoff)
if [(r[2], r[0]) for r in rows] == check:
    with open("questions/expected/q36.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([header] + rows)
    print("MATCH")
else:
    print("MISMATCH")