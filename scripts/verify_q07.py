import csv, sqlite3
from pathlib import Path

root = Path(__file__).resolve().parent.parent
con = sqlite3.connect(root / "data/db/Chinook_Sqlite.sqlite")

check = dict(con.execute("""
    SELECT i.BillingCountry,
           SUM(il.UnitPrice * il.Quantity) / COUNT(DISTINCT i.InvoiceId)
    FROM Invoice i JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
    GROUP BY i.BillingCountry
"""))

with open(root / "questions/expected/q07.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

ok = len(rows) == len(check) and all(
    abs(float(r["avg_invoice_value"]) - check[r["country"]]) < 0.01 for r in rows)
print("MATCH" if ok else "MISMATCH")