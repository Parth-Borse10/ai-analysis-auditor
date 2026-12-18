import sqlite3

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = [tuple(r) for r in con.execute(open("questions/sql/q09.sql").read()).fetchall()]
for r in rows:
    print(r)

totals = {}
for tid, price, qty in con.execute("SELECT TrackId, UnitPrice, Quantity FROM InvoiceLine"):
    totals[tid] = totals.get(tid, 0) + price * qty

top = sorted(totals.items(), key=lambda x: (-round(x[1], 2), x[0]))[:5]
check = [(con.execute("SELECT Name FROM Track WHERE TrackId=?", (tid,)).fetchone()[0],
          round(v, 2)) for tid, v in top]

print("independent:", check)
print("rows:", len(rows))
print("MATCH" if rows == check else "MISMATCH")
con.close()