import sqlite3
from pathlib import Path

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
rows = con.execute(Path("questions/sql/q17.sql").read_text()).fetchall()  # Id, Employee, Title, Manager

raw = con.execute("SELECT EmployeeId, FirstName || ' ' || LastName, ReportsTo FROM Employee").fetchall()
names = {eid: name for eid, name, _ in raw}
expected = {eid: names.get(boss) for eid, _, boss in raw}  # None when ReportsTo is NULL

print("rows:", len(rows), "| employees in table:", len(raw))
print("row count:", "MATCH" if len(rows) == len(raw) else "MISMATCH")
print("managers:", "MATCH" if all(r[3] == expected[r[0]] for r in rows) else "MISMATCH")
print("rows with no manager:", sum(1 for r in rows if r[3] is None), "(expected 1)")
con.close()