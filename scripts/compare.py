import csv, sqlite3
from collections import Counter
from itertools import permutations
from pathlib import Path

MODEL = "gemini-3.5-flash-lite"
con = sqlite3.connect("file:data/db/Chinook_Sqlite.sqlite?mode=ro", uri=True)

def run(path):
    sql = Path(path).read_text(encoding="utf-8-sig")
    return con.execute(sql).fetchall()

def clean(v):
    if isinstance(v, (int, float)):
        return f"{v:.2f}"
    return "" if v is None else str(v).strip()

def judge(expected, actual):
    if len(expected) != len(actual):
        return "WRONG_ROWS", f"expected {len(expected)}, got {len(actual)}"
    if not expected:
        return "PASS", ""
    need, have = len(expected[0]), len(actual[0])
    if have < need:
        return "MISSING_COLUMNS", f"expected {need}, got {have}"
    target = Counter(tuple(map(clean, r)) for r in expected)
    for cols in permutations(range(have), need):
        if Counter(tuple(clean(r[i]) for i in cols) for r in actual) == target:
            return "PASS", ""
    return "WRONG_VALUES", ""

report = []
for n in range(1, 41):
    qid = f"q{n:02d}"
    expected = run(f"questions/sql/{qid}.sql")
    try:
        verdict, detail = judge(expected, run(f"results/{MODEL}/{qid}.sql"))
    except Exception as e:
        verdict, detail = "ERROR", str(e)
    report.append([qid, verdict, detail])
    print(qid, verdict, detail)

with open(f"results/{MODEL}/report.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows([["id", "verdict", "detail"]] + report)
print(Counter(r[1] for r in report))