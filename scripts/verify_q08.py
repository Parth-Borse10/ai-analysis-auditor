import sqlite3

DB = "data/db/Chinook_Sqlite.sqlite"
SQL_FILE = "questions/sql/q08.sql"

con = sqlite3.connect(DB)
rows = con.execute(open(SQL_FILE).read()).fetchall()
for r in rows:
    print(r)

query_total = round(sum(r[1] for r in rows), 2)
true_total = round(con.execute(
    "SELECT SUM(UnitPrice * Quantity) FROM InvoiceLine").fetchone()[0], 2)

print("rows:", len(rows))
print("query total:", query_total, "| independent total:", true_total)
print("MATCH" if query_total == true_total else "MISMATCH")
con.close()