# 02 — Practical Skill Assessment

**EPS:** §10 · **Level targeted:** 1–2 · **Time:** 60–120 min total; split across sessions freely.

The goal is an honest starting point — not a test you can fail. Small practical tasks, not a blanket restart and not assumed proficiency.

## Rules

1. Work in `win_python_practice\challenges\assessment\`. One file per task: `a01.py`, `a02.py`, … Tests in `test_a01.py`, etc. when asked.
2. **Attempt from memory first** (≈5 min). Then references (docs, notes) allowed. Then hints/AI if still stuck. Record which you needed.
3. Stop a task at ~10–12 min. Rate it, move on. An unfinished task is useful data.
4. Run everything with `uv run python <file>` / `uv run pytest -q <file>`.

## Rating scale

| Score | Stage | Meaning |
|---|---|---|
| 0 | — | Couldn't complete even with references |
| 1 | Guided | Completed with references / hints / examples |
| 2 | Independent | Completed from memory; maybe a quick syntax lookup |
| 3 | Fluent | Completed quickly, cleanly, and you could explain every choice |

---

## Part 1 — Python language

### A01 · Values, types, f-strings (L1)
Print a Celsius→Fahrenheit table for -10 to 40 °C in steps of 10. Each row: `-10 °C = 14.0 °F` (one decimal place).
**Accept:** 6 rows, correct values, aligned formatting via f-string.

### A02 · Conditionals (L1)
Write `ticket_price(age: int, is_student: bool) -> int`: under 5 free; 5–17 → 8; 65+ → 9; students (any age 18–64) → 10; everyone else → 14.
**Accept:** prints correct price for ages 3, 12, 30 (student), 30 (not), 70.

### A03 · Loops (L1)
Write `digit_sum(n: int) -> int` that sums the digits of a non-negative integer **without** converting to `str`. Then print the first number above 1000 whose digit sum is 25.
**Accept:** `digit_sum(1234) == 10`; prints `1699`.

### A04 · Functions, defaults, returns (L1)
Write `make_slug(title, sep="-", max_len=30)`: lower-case, keep letters/digits, collapse everything else into single `sep`, trim `sep` from the ends, cut to `max_len`.
**Accept:** `make_slug("Hello, World!!  Python 3")` → `"hello-world-python-3"`; `make_slug("A B", sep="_")` → `"a_b"`.

### A05 · Lists & dicts (L2)
Given a paragraph string, return the 3 most common words (case-insensitive, punctuation stripped) as `[(word, count), ...]`, ties broken alphabetically.
**Accept:** works on a paragraph you write with a known answer. Bonus: do it once by hand with a dict, once with `collections.Counter`.

### A06 · String parsing + exceptions (L2)
Lines look like `name,age`. Write `parse_people(lines) -> list[dict]`. Skip blank lines. Bad rows (`"bob,abc"`, `"carol"`) are **collected** into an `errors` list instead of crashing; return both.
**Accept:** for `["ann,31", "", "bob,abc", "carol", "dan,22"]` → 2 people, 2 errors.

### A07 · Classes (L2)
`Inventory` class: `add(item, qty)`, `remove(item, qty)` (raise `ValueError` if not enough stock), `count(item)` (0 if unknown), `__len__` = number of distinct items, `__repr__` readable.
**Accept:** a short script exercises every method, including the error case inside `try/except`.

### A08 · Files (L2)
Write `notes.txt` (create it with your script) containing 5 lines. Read it back, write `summary.txt` with line count, word count, longest line. Use `pathlib.Path` and `with` blocks (or `Path.read_text/write_text`).
**Accept:** `summary.txt` exists with correct numbers; running twice gives the same result.

### A09 · Testing (L2–3)
Write `test_a02.py` with pytest tests for `ticket_price` (import it from `a02.py`). At least 5 tests including boundaries (4, 5, 17, 18, 64, 65).
**Accept:** `uv run pytest -q challenges\assessment` → all pass. Then **break** `ticket_price` deliberately and confirm a test fails.

### A10 · Reading a traceback (L1–2)
Run this, then explain **in one sentence** which line failed, the exception type, and why — before fixing it:

```python
prices = {"apple": 1.25, "pear": 0.9}
order = ["apple", "pear", "plum"]
total = 0
for item in order:
    total += prices[item]
print(f"Total: {total:.2f}")
```
**Accept:** correct explanation; fix that reports unknown items instead of crashing.

---

## Part 2 — Shared operations (PowerShell + tooling)

### O1 · Navigation (L1)
From any folder: go to `win_python_practice`, list files including hidden ones, show the full path, go up one level and back, create and delete an empty folder `tmp_o1`.
**Accept:** done without looking up any command.

### O2 · Runtime & environment inspection (L1–2)
Show: Python version, the path of the Python that `uv run` uses, installed packages in the project, and the contents of `pyproject.toml`.
*Commands you may need:* `uv run python -c ...`, `uv pip list` / `uv tree`, `Get-Content`.
**Accept:** you can explain the difference between system `python` and the project `.venv` Python.

### O3 · Dependencies (L2)
Add `rich` to the project, use it to print a colored line, then remove it. Check `pyproject.toml` and `uv.lock` before and after.
**Accept:** you can say what changed in each file and why the lockfile exists.

### O4 · Git basics (L1)
In `win_python_practice`: check status, stage only `challenges\assessment\a01.py`, view the staged diff, commit, view the log, then commit the rest.
**Accept:** used `git status`, `git add <path>`, `git diff --staged`, `git commit -m`, `git log --oneline` without help.

### O5 · Git undo (L2) — *disposable repo only*
In `scratch\git-o5\`: `git init`, make 3 commits. Then: undo an unstaged edit, unstage a staged file, and view what changed in the 2nd commit.
**Accept:** used `git restore`, `git restore --staged`, `git show <hash>`. Delete the folder afterward.

---

## Scoring → starting level

Record each score in [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md).

| Result | Starting point |
|---|---|
| A01–A04 mostly 0–1 | **Language L1, Guided.** Routines use the L1 pool; challenges PY-C-001…004. |
| A01–A04 mostly 2+, A05–A08 mostly 0–1 | **Language L1 Independent → L2 Guided.** Mix L1/L2 routine pools. |
| A05–A08 mostly 2+ | **Language L2 Independent.** L2 pool; start L2/L3 challenges. |
| A09 ≥ 2 | Testing can be added to *every* routine step 5 immediately. |
| O1–O2 mostly 0–1 | Ops L1: start every session with the full Variant S routine for 3–5 sessions. |
| O3–O5 mostly 2+ | Ops L2: rotate in branching, dependency, and diagnosis drills. |

Levels are tracked **per skill**, not as one number. It's normal to be L2 in collections and L1 in Git.

## Reassessment

- Re-run a **different** version of this assessment every 6–8 weeks of active practice (ask for "an unseen Level N Python assessment in the format of 02_ASSESSMENT.md").
- Never re-use the same tasks for reassessment — that measures memory, not skill.
