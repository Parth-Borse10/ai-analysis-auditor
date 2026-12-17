import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent.parent
con = sqlite3.connect(root / "data/db/Chinook_Sqlite.sqlite")
sql = (root / "questions/sql/q05.sql").read_text(encoding="utf-8")
rows = con.execute(sql).fetchall()

for r in rows:
    print(r)

total = round(sum(r[1] for r in rows), 2)
check = round(con.execute("SELECT SUM(UnitPrice * Quantity) FROM InvoiceLine").fetchone()[0], 2)
print(total, check, "MATCH" if total == check else "MISMATCH")