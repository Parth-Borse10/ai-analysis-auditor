import csv, json, sqlite3
from pathlib import Path

MODEL = "gemini-3.5-flash-lite"
con = sqlite3.connect("file:data/db/Chinook_Sqlite.sqlite?mode=ro", uri=True)
catalog = json.loads(Path("questions/catalog.json").read_text(encoding="utf-8-sig"))
questions = {q["id"]: q["question"] for q in catalog}

with open(f"results/{MODEL}/report.csv", encoding="utf-8") as f, open("review.txt", "w", encoding="utf-8") as out:
    for r in csv.DictReader(f):
        if r["verdict"] == "PASS":
            continue
        out.write(f"\n=== {r['id']} {r['verdict']} {r['detail']}\nQ: {questions[r['id']]}\n")
        for label, path in (("MINE", f"questions/sql/{r['id']}.sql"), ("AI", f"results/{MODEL}/{r['id']}.sql")):
            sql = Path(path).read_text(encoding="utf-8-sig").strip()
            cur = con.execute(sql)
            cols = [c[0] for c in cur.description]
            out.write(f"--- {label}\n{sql}\n-> {cols} {cur.fetchmany(3)}\n")

print("review.txt written")