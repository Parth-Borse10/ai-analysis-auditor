import sqlite3

con = sqlite3.connect("file:data/db/Chinook_Sqlite.sqlite?mode=ro", uri=True)

# 1. Columns in each table
for t in ["Invoice", "InvoiceLine", "Track", "Genre"]:
    cols = [row[1] for row in con.execute(f"PRAGMA table_info({t})")]
    print(t, cols)

# 2. Row count before and after joining
print("Invoices:", con.execute("SELECT COUNT(*) FROM Invoice").fetchone()[0])
rows, invoices = con.execute("""
    SELECT COUNT(*), COUNT(DISTINCT i.InvoiceId)
    FROM Invoice i
    JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
""").fetchone()
print("Rows after join:", rows, "| Distinct invoices:", invoices)

# 3. Revenue by genre (top 5)
query = """
    SELECT g.Name, ROUND(SUM(il.UnitPrice * il.Quantity), 2) AS revenue
    FROM InvoiceLine il
    JOIN Track t ON t.TrackId = il.TrackId
    JOIN Genre g ON g.GenreId = t.GenreId
    GROUP BY g.Name
    ORDER BY revenue DESC
    LIMIT 5
"""
for row in con.execute(query):
    print(row)

con.close()    #must stay last
