# resume-match

Upload a resume PDF, paste a job description, and see which skills the job asks for that your resume does not mention.

**Live:** https://resume-match.kikilabs.in

FastAPI, no database, no API keys, no LLM calls. Everything runs in memory on a 512 MB instance.

![Result page: a 52.9% match score, a 52.0% weighted score, 9 matching skills in green and 8 missing skills in red, both numbered and sorted by how often the job description mentions each one](docs/screenshots/result.png)

<sub>Screenshots use a made-up resume and job description.</sub>

| Upload form | A file it cannot read | Every skill it knows |
|---|---|---|
| ![Upload form with a job description box and a PDF upload](docs/screenshots/home.png) | ![The form again, with a red error message and the job description still filled in](docs/screenshots/error.png) | ![The skills page: 13 collapsible domains, two of them open showing their skills](docs/screenshots/skills.png) |

---

## How it works

```
resume PDF ──pdf_to_text()──┐
                            ├── normalise()   NFKC, de-hyphenate, collapse whitespace
job description text ───────┘
                                  │
                                  │  lowercase, line breaks -> spaces
                                  │  SKILL_PHRASES   "power bi" -> "powerbi"   (before the split)
                                  │  split on [^a-z0-9+#]+
                                  │  SKILL_ALIASES   "psql" -> "postgresql"    (after the split)
                                  │  keep known skills, count them (Counter)
                                  ▼
                     skill counts  ->  match score, weighted score, sorted lists
```

**Match score = matched skills / skills in the job description.** It divides by the job description on purpose: the question is "am I missing what they asked for", so extra skills on the resume never lower the score.

**Weighted score** counts each skill by how often the job description mentions it. If the JD says Power BI four times and Looker once, missing Power BI costs four times as much. Only the job description's counts are used: repeating a word on the resume changes nothing, so keyword stuffing does not help.

Both lists are sorted by how often the job description mentions each skill, so the first missing skill is the one to fix first.

---

## Why a vocabulary instead of a stopword list

The first version compared every word and removed common English with a blacklist. It scored a real Data Analyst posting at **26%**, and 54 of the "missing keywords" were words like `overviewjob`, `bachelor` and `like`. A blacklist has to list everything that is *not* a skill, which never finishes.

A vocabulary turns it around: only known skills (509 today, in `config.py`, all browsable on the **Skills** page at `/skills`) can match, so everything else is invisible. The same posting scored **~47-54%** with every word in both lists a real skill.

Two rules keep the vocabulary honest:

- **Token rule.** The tokeniser keeps only `a-z`, `0-9`, `+` and `#`, so every skill is one token (`c++`, `postgresql`). Multi-word or punctuated skills (`power bi`, `node.js`) live in `SKILL_PHRASES`, which rewrites them into one token before the split.
- **Ambiguity rule.** Matching cannot see context, so words that are usually plain English are not skills on their own: `rest` ("the rest of the team"), `solid`, `batch`, `cv`, `go`, `mobile`, `requirements`. Only the phrase counts (`rest api`, `solid principles`, `golang`).

---

## Design notes

- **NFKC normalisation is the most important line.** PDFs often store `fl` as one ligature character, so `Airflow` in the text is not the string `"Airflow"`, and the match fails silently. NFKC flattens it back.
- **The parser takes bytes, not a path.** `io.BytesIO` wraps the upload, and nothing is written to disk (the host's disk is wiped on restart anyway).
- **Phrases use `str.replace`, longest first.** Longest first so `google cloud platform` wins over `google cloud`. Plain replace, not regex, because entries like `.net` contain a `.`, which in a regex would match the `rnet` in `internet`. The cost: replace matches substrings, so the phrase `sql server` is not in the table (it would break `mysql server`). SQL Server is still a skill, matched through the alias `mssql`.
- **Routes are `def`, not `async def`.** pdfplumber blocks the CPU. FastAPI runs `def` routes in a threadpool, so one slow parse does not freeze the server.
- **No JavaScript.** Server-rendered Jinja2 templates; the Skills page uses plain HTML `<details>` to open and close each domain; `DISPLAY_NAMES` is a Jinja filter that turns `powerbi` back into `Power BI` only at display time.

---

## Error handling

**Raise deep, handle shallow.** The parser and the route only raise; `handlers.py` decides what the user sees.

| Error (all children of `ResumeError`) | When |
|---|---|
| `NotAPdfError` | the file is not a PDF, or pdfplumber cannot open it |
| `ResumeParseError` | a scanned PDF with no text layer |
| `FileTooLargeError` | over 5 MB |

- Any `ResumeError` returns **400**: the form again, the message in red, the job description still filled in.
- Anything else returns **500** with a plain error page. No traceback reaches the user.

An unreadable PDF fails loudly on purpose. A silent 0% would be worse than an error.

---

## Run it locally

```bash
git clone https://github.com/Jaskirat-2004/resume-match.git
cd resume-match
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:my_app --reload    # open http://127.0.0.1:8000
```

Tests (run from the repo root, so `parser` can be imported):

```bash
pip install pytest
python -m pytest
```

Tested on Python 3.12 and 3.13. Deployed on Render's free tier with `uvicorn main:my_app --host 0.0.0.0 --port $PORT`; the first request after the instance sleeps takes about 50 seconds.

```
main.py       routes, logging       config.py    skill vocabulary
parser.py     PDF -> clean text     errors.py    ResumeError hierarchy
analyzer.py   skills and score      handlers.py  400 / 500 handlers
templates/    Jinja2 pages          tests/       pytest
static/       style.css             docs/        screenshots
```

Routes: `GET /` the form, `POST /result` the comparison, `GET /skills` the vocabulary, `GET /health` a JSON liveness check.

---

## Known limitations

- Required and preferred skills count the same.
- No semantic matching: "built ETL pipelines" does not match "data pipeline development".
- No context: `excel` in "excel in a fast-paced team" counts as Microsoft Excel.
- The vocabulary is hand-curated; a skill nobody added cannot be seen.
- Tests cover `normalise()` only; the scoring is checked by hand.

## Roadmap

1. Whole-word phrase matching, so the phrase `SQL Server` can be matched safely.
2. A loading message for the cold start.
3. Tests for the analyzer and the error paths.
4. A JSON API (`POST /api/match`) so other tools can use it: JSON error responses and a rate limit first.
5. Filter the Skills page by job role (`skills_for_role()` already exists in `config.py`).
6. Parse checks (email, phone, section headers), the part of ATS behaviour that actually rejects people.
7. Embeddings for semantic matching.

---

## Why

I kept applying to roles and having no idea whether my resume actually contained what the posting asked for. Reading them side by side does not work, you see what you expect to see.

It is also the coded version of an agent I built earlier that reviewed profiles, where the underlying flaw was that it confidently scored fields it had failed to read. Doing the parsing myself means that when something cannot be read, it says so.
