# AI Analysis Auditor

**[▶ View the live results page](https://parth-borse10.github.io/ai-analysis-auditor/)**


Can you trust SQL written by AI? This project tests AI-generated SQL
against 40 business questions with checked reference queries.

## Results: Gemini 3.5 Flash-Lite (one run, December 2026)

| Outcome | Questions |
|---|---|
| Passed automatic check | 18 |
| Correct, but checker too strict | 16 |
| Unclear question | 3 |
| AI mistake | 3 |

**34 of 40 answers were correct (85%) after manual review.**

## Key finding
All 3 mistakes grouped data at the wrong level. The queries ran without
errors but returned wrong results.

| Question | Expected | AI returned |
|---|---|---|
| q16: top customer per country | 24 rows | 15 rows |
| q22: new customers per year | 2 rows | 59 rows |
| q34: invoices with 3+ genres per year | 5 rows | 90 rows |

## How it works
1. Build a prompt from the database schema and each question.
2. Collect SQL from the Gemini API.
3. Run it on a read-only database and compare with the reference result.
4. Review every failure by hand.

## Run it
Needs Python, the Chinook SQLite database at `data/db/Chinook_Sqlite.sqlite`
and a Gemini API key in a `.env` file (`GEMINI_API_KEY=your_key`).

```
pip install google-genai
python scripts/build_prompts.py
python scripts/ask_ai.py
python scripts/compare.py
```

`ask_ai.py` skips saved answers. Move the results folder to collect new ones.

## Limitations
- One model, one run, one small sample database.
- Row order is not checked, so ranking order is not verified.
- Manual review involves judgement. See `final.csv` in `results/`.
- q08, q29 and q32 need clearer wording.

Database: [Chinook](https://github.com/lerocha/chinook-database)
