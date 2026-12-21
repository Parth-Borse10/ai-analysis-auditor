import getpass, os, sys, time
from google import genai

MODEL = "gemini-3.5-flash-lite"
limit = int(sys.argv[1]) if len(sys.argv) > 1 else 40
key = open(".env", encoding="utf-8-sig").read().split("=", 1)[1].strip()
client = genai.Client(api_key=key)
os.makedirs(f"results/{MODEL}", exist_ok=True)

for n in range(1, limit + 1):
    qid = f"q{n:02d}"
    out = f"results/{MODEL}/{qid}.sql"
    if os.path.exists(out):
        continue
    with open(f"prompts/{qid}.txt", encoding="utf-8") as f:
        prompt = f.read()
    answer = client.interactions.create(model=MODEL, input=prompt).output_text
    sql = answer.replace("```sqlite", "").replace("```sql", "").replace("```", "").strip()
    with open(out, "w", encoding="utf-8") as f:
        f.write(sql + "\n")
    print(qid, "saved")
    time.sleep(10)
