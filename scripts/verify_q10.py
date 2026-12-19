import sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent.parent
con = sqlite3.connect(root / "data" / "db" / "Chinook_Sqlite.sqlite")

rows = con.execute((root / "questions" / "sql" / "q10.sql").read_text()).fetchall()
q_total = round(sum(r[1] for r in rows), 2)
truth = round(con.execute("SELECT SUM(UnitPrice * Quantity) FROM InvoiceLine").fetchone()[0], 2)

for r in rows:
    print(r)
print("rows:", len(rows), "| query total:", q_total, "| InvoiceLine total:", truth)
print("MATCH" if q_total == truth else "MISMATCH")