import sqlite3
import pandas as pd

# Open the database in read-only mode, so nothing can change it
conn = sqlite3.connect("file:data/db/Chinook_Sqlite.sqlite?mode=ro", uri=True)

queries = {
    "Customers": "SELECT COUNT(*) FROM Customer",
    "Invoices": "SELECT COUNT(*) FROM Invoice",
    "Correct revenue": "SELECT SUM(Total) FROM Invoice",
    "Wrong revenue (fan-out)": """
        SELECT SUM(i.Total)
        FROM Invoice i
        JOIN InvoiceLine l ON i.InvoiceId = l.InvoiceId
    """,
    "Customers without company": "SELECT COUNT(*) FROM Customer WHERE Company IS NULL",
}

for name, sql in queries.items():
    print(name)
    print(pd.read_sql_query(sql, conn), "\n")

conn.close()