import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "db" / "Chinook_Sqlite.sqlite"
SQL_PATH = ROOT / "questions" / "sql" / "q01.sql"

with sqlite3.connect(DB_PATH) as conn:
    
    rows = conn.execute(SQL_PATH.read_text()).fetchall()
    
    total = conn.execute(
        "SELECT ROUND(SUM(UnitPrice * Quantity), 2) FROM InvoiceLine"
    ).fetchone()[0]
    
print("Genre revenue (all rows):")
for genre, revenue in rows:
    print(f" {genre:<25} {revenue}")
    
genre_sum = round(sum(r[1] for r in rows), 2)
print()
print(f"Rows returned : {len(rows)}")
print(f"Sum of genre  : {genre_sum}")
print(f"Independent total: {total}")
print("MATCH" if abs(genre_sum - total)< 0.05 else "MISMATCH - investigate")
