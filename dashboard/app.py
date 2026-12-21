import json
from pathlib import Path
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
MODEL = "gemini-3.5-flash-lite"
LABELS = {"correct": "Passed", "correct_checker_strict": "Correct (checker too strict)",
          "unclear_question": "Unclear question", "ai_mistake": "AI mistake"}

st.set_page_config(page_title="AI Analysis Auditor", layout="wide")
df = pd.read_csv(ROOT / "results" / MODEL / "final.csv")
catalog = json.loads((ROOT / "questions/catalog.json").read_text(encoding="utf-8-sig"))
df["question"] = df["id"].map({q["id"]: q["question"] for q in catalog})
df["outcome"] = df["review"].map(LABELS)

st.title("AI Analysis Auditor")
st.write(f"Can you trust SQL written by AI? {len(df)} business questions tested on {MODEL}.")

counts = df["review"].value_counts()
correct = counts.get("correct", 0) + counts.get("correct_checker_strict", 0)
a, b, c = st.columns(3)
a.metric("Correct after review", f"{correct}/{len(df)}")
b.metric("AI mistakes", int(counts.get("ai_mistake", 0)))
c.metric("Unclear questions", int(counts.get("unclear_question", 0)))
st.bar_chart(df["outcome"].value_counts())

choice = st.multiselect("Show outcomes", list(LABELS.values()), default=["AI mistake"])
shown = df[df["outcome"].isin(choice)]
st.dataframe(shown[["id", "question", "outcome"]], hide_index=True)

if not shown.empty:
    qid = st.selectbox("Inspect a question", shown["id"])
    st.subheader(df.loc[df["id"] == qid, "question"].iloc[0])
    left, right = st.columns(2)
    left.caption("Reference SQL")
    left.code((ROOT / f"questions/sql/{qid}.sql").read_text(encoding="utf-8-sig"), language="sql")
    right.caption("AI SQL")
    right.code((ROOT / f"results/{MODEL}/{qid}.sql").read_text(encoding="utf-8-sig"), language="sql")

st.caption("One model, one run. Row order was not checked. Failures were reviewed by hand.")