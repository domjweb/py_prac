# 05 — Challenge Catalog

**EPS:** §3B · **Time:** 15–25 min per challenge (Track B: one; Track A: one or two)

Challenges are **unfamiliar on purpose**. Unlike routines, don't repeat the same challenge — once one is done, it's done (you can repeat a *variant* later).

## How to work a challenge

1. Read the spec. Restate the goal in one sentence in a comment at the top of your file.
2. Work in `3_mac_python_practice/challenges/py-c-###\`.
3. Write or copy the acceptance tests **first** where given; run them and watch them fail.
4. Attempt independently for at least 10 minutes before opening any hint.
5. Open hints **one tier at a time**. Note which tier you reached in your log.
6. Done = acceptance criteria pass. Then commit: `git commit -m "PY-C-###: <title>"`.

**Types:** **V** Variation · **C** Combination · **Dx** Diagnosis · **De** Design

| ID | Title | Lvl | Type |
|---|---|---|---|
| [PY-C-001](#py-c-001--receipt-formatter) | Receipt formatter | 1 | V |
| [PY-C-002](#py-c-002--fix-the-average) | Fix the average | 1 | Dx |
| [PY-C-003](#py-c-003--streak-counter) | Streak counter | 1 | V |
| [PY-C-004](#py-c-004--the-string-glue-bug) | The string-glue bug | 1 | Dx |
| [PY-C-005](#py-c-005--run-length-encoding) | Run-length encoding | 1–2 | C |
| [PY-C-006](#py-c-006--disappearing-negatives) | Disappearing negatives | 2 | Dx |
| [PY-C-007](#py-c-007--sticky-default) | Sticky default | 2 | Dx |
| [PY-C-008](#py-c-008--gradebook-from-csv) | Gradebook from CSV | 2 | C |
| [PY-C-009](#py-c-009--contact-book-data-model) | Contact book data model | 2 | De |
| [PY-C-010](#py-c-010--works-on-my-folder) | Works on my folder | 2 | Dx |
| [PY-C-011](#py-c-011--the-missing-module) | The missing module | 2 | Dx (env) |
| [PY-C-012](#py-c-012--change-maker) | Change maker | 2 | V |
| [PY-C-013](#py-c-013--parking-garage-class) | Parking garage class | 2 | C |
| [PY-C-014](#py-c-014--interval-merger) | Interval merger | 3 | V |
| [PY-C-015](#py-c-015--retry-helper-design) | Retry helper design | 3 | De |
| [PY-C-016](#py-c-016--log-level-report) | Log level report | 3 | C |

---

### PY-C-001 · Receipt formatter
- **Level / type:** 1 / Variation (f-strings, loops)
- **Goal:** `format_receipt(items: list[tuple[str, int, float]], tax_rate: float) -> str` where each item is `(name, qty, unit_price)`.
- **Constraints:** Names left-aligned in 15 chars; qty right-aligned in 3; line total right-aligned in 8 with 2 decimals. Then `Subtotal`, `Tax`, `Total` lines. Round only when displaying.
- **Acceptance:**
  ```python
  r = format_receipt([("Coffee", 2, 3.5), ("Bagel", 1, 2.25)], 0.08)
  assert "Coffee" in r and "7.00" in r
  assert r.strip().splitlines()[-1].endswith("9.99")
  assert len(r.strip().splitlines()) == 5
  ```
<details><summary>Hint 1</summary>Build a list of lines and <code>"\n".join(...)</code> at the end.</details>
<details><summary>Hint 2</summary>Format spec: <code>f"{name:<15}{qty:>3}{total:>8.2f}"</code>.</details>

- **Extension:** Group duplicate item names before printing.

### PY-C-002 · Fix the average
- **Level / type:** 1 / Diagnosis
- **Starting state:**
  ```python
  def average(numbers):
      total = 0
      for n in numbers:
          total =+ n
      return total / len(numbers)

  print(average([2, 4, 6]))
  print(average([]))
  ```
- **Goal:** Find and fix every defect. An empty list must raise `ValueError("numbers must not be empty")`.
- **Acceptance:** `average([2, 4, 6]) == 4`; `average([5]) == 5`; `pytest.raises(ValueError)` for `[]`.
- **Rule:** Before fixing, write in a comment *what the code actually does* on each bad line.
<details><summary>Hint 1</summary>The first printed value is wrong — trace <code>total</code> by hand for each loop iteration.</details>
<details><summary>Hint 2</summary>Look very closely at the operator on line 4. Python reads it as two separate tokens.</details>

### PY-C-003 · Streak counter
- **Level / type:** 1 / Variation (loops, state)
- **Goal:** `longest_streak(days: list[bool]) -> int` — the longest run of consecutive `True`.
- **Acceptance:** `[]→0`, `[False]→0`, `[True,True,False,True]→2`, `[True]*5→5`.
- **Constraint:** One pass, no slicing.
- **Extension:** Return `(length, start_index)`; then accept a string like `"YYNYYY"`.
<details><summary>Hint 1</summary>You need two variables: current run and best run.</details>

### PY-C-004 · The string-glue bug
- **Level / type:** 1 / Diagnosis
- **Starting state:**
  ```python
  def report(name, score, attempts):
      return "Player " + name + " scored " + score + " points in " + attempts + " tries"

  print(report("Ada", 42, 3))
  ```
- **Goal:** Explain the traceback (type, cause), then fix it **two** ways: conversion, and an f-string. Keep the f-string version.
- **Acceptance:** returns `"Player Ada scored 42 points in 3 tries"`; add a test where `attempts == 1` returns `"1 try"` (singular).

### PY-C-005 · Run-length encoding
- **Level / type:** 1–2 / Combination (strings, loops, functions, tests)
- **Goal:** `encode("aaabccdddd") -> "a3b1c2d4"` and `decode("a3b1c2d4") -> "aaabccdddd"`.
- **Constraints:** Counts can exceed 9 (`"a12"`). Letters only in input to `encode`.
- **Acceptance:** for 5 strings you choose, `decode(encode(s)) == s`; `encode("") == ""`; `decode("x10") == "x" * 10`.
<details><summary>Hint 1</summary>For <code>decode</code>, collect digits until you hit the next letter.</details>
<details><summary>Hint 2</summary><code>str.isdigit()</code> and building a number string, then <code>int(...)</code>.</details>

### PY-C-006 · Disappearing negatives
- **Level / type:** 2 / Diagnosis (mutation while iterating)
- **Starting state:**
  ```python
  def remove_negatives(values):
      for v in values:
          if v < 0:
              values.remove(v)
      return values
  ```
- **Goal:** Find the input that breaks it, explain *why*, then fix it.
- **Acceptance:** `remove_negatives([-1, -2, 3]) == [3]`; `remove_negatives([1, -1, -1, 2]) == [1, 2]`; the **original list is unchanged** after the call.
<details><summary>Hint 1</summary>Try <code>[-1, -2, 3]</code> and add a print of the index/value each iteration.</details>
<details><summary>Hint 2</summary>Removing shifts every later item left by one; the loop's position doesn't shift with it.</details>

### PY-C-007 · Sticky default
- **Level / type:** 2 / Diagnosis
- **Starting state:**
  ```python
  def add_tag(tag, tags=[]):
      tags.append(tag)
      return tags

  a = add_tag("python")
  b = add_tag("git")
  print(a, b)
  ```
- **Goal:** Predict the output **before running it**. Run it. Explain the difference. Fix.
- **Acceptance:** two separate calls without `tags` return `["python"]` and `["git"]`; passing an existing list still appends to it.

### PY-C-008 · Gradebook from CSV
- **Level / type:** 2 / Combination (files, dicts, exceptions, tests)
- **Goal:** Script reads `grades.csv` (`student,assignment,score`) and writes `report.json`: per student average (1 decimal), highest assignment, and a list of rejected rows with reasons.
- **Constraints:** Use `csv` + `json` + `pathlib`. Scores outside 0–100 or non-numeric are rejected, not fatal. Create your own `grades.csv` with ≥10 rows including 3 bad ones.
- **Acceptance:** tests using `tmp_path` (look it up!) prove: averages correct, bad rows listed, missing input file gives a clear error message (not a traceback) when run as a script.
<details><summary>Hint 1</summary>Split into <code>load_rows(path)</code>, <code>summarize(rows)</code>, <code>write_report(data, path)</code>. Test <code>summarize</code> without any files.</details>
<details><summary>Hint 2</summary><code>csv.DictReader</code> gives you dicts keyed by header.</details>

### PY-C-009 · Contact book data model
- **Level / type:** 2 / Design
- **Goal:** Choose a data structure for a contact book that supports: add, find by name (case-insensitive), find all by city, update phone, list sorted by last name.
- **Deliverable:** (1) A `DESIGN.md` comparing *list of dicts* vs *dict keyed by name* vs *class + dict index* — 3–5 lines each on speed, simplicity, duplicate names. (2) Acceptance tests written **before** code. (3) An implementation of your choice.
- **Acceptance:** all your tests pass; the design note states one tradeoff you accepted.

### PY-C-010 · Works on my folder
- **Level / type:** 2 / Diagnosis (paths, working directory)
- **Starting state:** in `challenges/py-c-010\`, create `words.txt` (a few lines) and:
  ```python
  # count_words.py
  with open("words.txt") as f:
      print(len(f.read().split()))
  ```
  Run it from inside the folder (works), then from `3_mac_python_practice` root: `uv run python challenges/py-c-010/count_words.py`.
- **Goal:** Explain why it fails from the root. Fix so it works from **any** current directory.
- **Acceptance:** succeeds from root, from its own folder, and from `$HOME`.
<details><summary>Hint 1</summary>Print <code>Path.cwd()</code> in both cases.</details>
<details><summary>Hint 2</summary><code>Path(__file__)</code> knows where the script lives.</details>

### PY-C-011 · The missing module
- **Level / type:** 2 / Diagnosis (environment)
- **Starting state:** in `scratch\`, `uv init env-lab`, `cd` into it, write `main.py` with `import requests` and a `print(requests.__version__)`. Then run `python3 -m pip install --user requests` (the **system** Python; macOS/Homebrew may refuse with an `externally-managed-environment` error — read it and explain it, that's useful data) and run `uv run main.py`.
- **Goal:** Explain why it fails even though you "installed requests". Prove it with evidence (which interpreter, where packages live). Fix it the uv way.
- **Acceptance:** you show both `sys.executable` paths; `uv run main.py` prints a version; `requests` appears in `pyproject.toml`. **Cleanup:** `python3 -m pip uninstall requests` (if it installed); delete `scratch/env-lab`.
<details><summary>Hint 1</summary><code>python -c "import sys; print(sys.executable)"</code> vs <code>uv run python -c "..."</code>.</details>

### PY-C-012 · Change maker
- **Level / type:** 2 / Variation
- **Goal:** `make_change(amount_cents: int, coins: list[int]) -> dict[int, int]` using fewest coins with a greedy approach.
- **Acceptance:** `make_change(68, [25, 10, 5, 1]) == {25: 2, 10: 1, 5: 1, 1: 3}`; zero-count coins omitted; negative amount raises `ValueError`.
- **Extension (L3):** Find a coin set where greedy is **not** optimal and write a test that demonstrates it.

### PY-C-013 · Parking garage class
- **Level / type:** 2 / Combination (OOP, exceptions, dicts)
- **Goal:** `Garage(capacity)` with `park(plate)`, `leave(plate) -> int` (returns fee), `available` property. Fee: first hour free, then 3 per started hour; times passed in as integer minutes (`park(plate, at_minute)`).
- **Acceptance:** tests for: full garage raises `GarageFull` (your custom exception); leaving an unknown plate raises `KeyError` with a clear message; same plate can't park twice; fees for 30, 60, 61, 180 minutes.

### PY-C-014 · Interval merger
- **Level / type:** 3 / Variation (sorting, algorithms)
- **Goal:** `merge(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]` merges overlapping/touching intervals.
- **Acceptance (use `@pytest.mark.parametrize`):** `[(1,3),(2,6),(8,10)] → [(1,6),(8,10)]`; `[(5,7),(1,2),(2,4)] → [(1,4),(5,7)]`; `[] → []`; `[(1,10),(2,3)] → [(1,10)]`.

### PY-C-015 · Retry helper design
- **Level / type:** 3 / Design
- **Goal:** Design `retry(func, attempts, delay_s, exceptions)` — calls `func`, retries on listed exceptions, re-raises after the last attempt.
- **Deliverable:** short design note: what should the signature be (function vs decorator)? Fixed vs exponential delay? How do you test it without actually sleeping? Then implement + test.
- **Acceptance:** tests run in < 1 second total; prove: success on 3rd try, failure after N tries re-raises original exception, non-listed exceptions are not retried.
<details><summary>Hint 1</summary>Let the caller pass in the sleep function (default <code>time.sleep</code>); tests pass a fake.</details>

### PY-C-016 · Log level report
- **Level / type:** 3 / Combination (re, dataclasses, generators, CLI)
- **Goal:** CLI `uv run python logreport.py app.log --level ERROR --since 2026-11-01` prints count per level and the last 5 matching messages.
- **Constraints:** Lines look like `2026-11-18 14:02:11 [ERROR] payment: timeout after 30s`. Parse with `re` into a `@dataclass`. Read lazily with a generator. Malformed lines counted, not fatal.
- **Acceptance:** tests on a fixture log you write (≥20 lines, 2 malformed); `--help` works; unknown level exits with a non-zero code and a clear message.

---

## Getting fresh challenges (ChatGPT / Claude)

When the catalog runs low, or for every Track A session, generate new ones:

> Using my Engineering Practice System and the format of `05_CHALLENGES.md`, give me **one** new Python challenge. Level **[N]**, type **[Variation / Combination / Diagnosis / Design]**, topic **[topic or "your choice from Level N"]**, ~**[15/25]** minutes. Include goal, constraints, starting state if diagnosis, and runnable acceptance tests. Put 2–3 tiered hints at the end, clearly separated. **Do not include a solution.** Don't reuse: [list recent challenge titles].

When submitting your attempt for review:

> Here's my attempt at [ID]. Tests [pass/fail — paste output]. Review for correctness, readability, and one thing I could do more idiomatically. Don't rewrite the whole thing — point to lines.

Append good generated challenges to this file with the next free ID.
