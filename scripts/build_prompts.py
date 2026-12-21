import json, os, sqlite3

con = sqlite3.connect("data/db/Chinook_Sqlite.sqlite")
schema = "\n\n".join(r[0] for r in con.execute(
    "SELECT sql FROM sqlite_master WHERE type='table' AND sql IS NOT NULL"))

with open("questions/catalog.json", encoding="utf-8") as f:
    catalog = json.load(f)

os.makedirs("prompts", exist_ok=True)
for q in catalog:
    text = (f"You are a data analyst. Using this SQLite database:\n\n{schema}\n\n"
            f"Question: {q['question']}\n\n"
            "Reply with one SQLite query only, with no explanation.")
    with open(f"prompts/{q['id']}.txt", "w", encoding="utf-8") as f:
        f.write(text)

print(len(catalog), "prompts written,", schema.count("CREATE TABLE"), "tables in schema")