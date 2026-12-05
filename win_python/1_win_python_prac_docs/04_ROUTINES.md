# 04 — Repeatable Routines (Warm-up)

**EPS:** §3A · **Time:** 10–20 min (15 default)

**Fixed steps, rotating content.** The *sequence* below should become automatic. The *problem* you implement in step 4 changes every time — pull it from the pools in §3. Rehearse from memory first; use this page only after an honest attempt.

> The practice repo lives at `$HOME\Repos\win_python\win_python_practice`, outside OneDrive. If you ever move it, update `$practice` below and rebuild `.venv` with `uv sync`.

## 1. The standard sequence (EPS 7 steps, Windows PowerShell)

```powershell
# 1. Navigate & inspect
$practice = "$HOME\Repos\win_python\win_python_practice"
Set-Location $practice
Get-Location; Get-ChildItem
git status

# 2. Runtime & environment
python --version; uv --version; git --version
uv run python -c "import sys; print(sys.executable)"

# 3. Open/configure the drill folder (topic folder + today's file)
New-Item -ItemType Directory -Force routines\<topic> | Out-Null
code routines\<topic>            # or open in your editor of choice

# 4. Implement the drill (see §3 pools)   → routines\<topic>\<name>.py

# 5. Run, test, inspect failures
uv run python routines\<topic>\<name>.py
uv run pytest -q routines\<topic>

# 6. Review & commit
git status
git diff
git add routines\<topic>
git commit -m "Drill: <topic> - <what you practiced>"

# 7. Record (one line in 08_PROGRESS_LOG.md): drill, assistance, friction, next review
```

**Naming:** `<topic>` = `strings`, `loops`, `functions`, `dicts`, `classes`, `files`, `exceptions`, … `<name>` = short description, e.g. `vowel_count.py` + `test_vowel_count.py`.

## 2. Variants (rotate — don't run the same variant every day)

| Variant | When | What changes |
|---|---|---|
| **M — Maintenance** (default) | Most sessions | Standard sequence above in the existing practice repo. |
| **S — Setup from scratch** | ~1 in 4 sessions; every session for your first 3–5 if O1/O2 were weak | In `scratch\`: `uv init drill-<date>` → `Set-Location` into it → `uv add --dev pytest` → write code + test → `git init` → commit. Delete the folder at the end (`Remove-Item -Recurse -Force scratch\drill-<date>` — check the path first). |
| **I — Inspect & recall** | ~1 in 5 sessions, or tired days | No new code. Re-open a drill from 1–3 weeks ago, **re-implement it from memory in a new file**, compare with the old version (`git log`, `git show`). Run old tests against new code. |
| **D — Diagnose** | ~1 in 5 sessions | Take an old passing drill, introduce one bug (or ask AI to "break this in one subtle way, don't tell me where"), restore with debugging only — no `git diff` peeking until fixed. |

Don't commit throwaway output with no learning value (EPS §3A). Variant S lives in `scratch\` which is git-ignored on purpose.

## 3. Rotating content pools

Pick one item per session. Rotate **inputs and twists** — when you repeat an item, change the data, constraint, or signature. Each item: write the function, a `main` that demonstrates it, and **at least 2 tests** (add tests from day one even if you feel shaky — that's how they become routine).

### Level 1 pool — syntax, control flow, functions

| # | Drill | Twist ideas for repeats |
|---|---|---|
| 1.1 | Count vowels in a string | Return dict per vowel; ignore accents; count consonants |
| 1.2 | Number classifier: positive/negative/zero, even/odd | Classify a whole list; return counts |
| 1.3 | Sum/avg/min/max of a list **without** built-ins | Then with built-ins; handle empty list |
| 1.4 | Reverse a string / check palindrome | Ignore spaces & punctuation; sentence palindrome |
| 1.5 | Multiplication table printer with formatting | Width parameter; only odd rows |
| 1.6 | Guess-the-number game with `while` + `input` | Limit attempts; testable `check_guess()` function |
| 1.7 | Temperature / unit converter | Unit chosen by argument; reject bad units |
| 1.8 | FizzBuzz variant with custom rules | Rules passed in as a list of `(divisor, word)` |
| 1.9 | Leap year + days-in-month | Validate inputs; count days between two dates (no `datetime`) |
| 1.10 | Simple interest / loan payoff loop | Months until balance ≤ 0; print schedule |
| 1.11 | Password strength checker | Return list of failed rules |
| 1.12 | Largest digit / digit frequency in an int | No `str()` allowed |

### Level 2 pool — collections, modules, OOP, exceptions, files

| # | Drill | Twist ideas for repeats |
|---|---|---|
| 2.1 | Word frequency dict from text | `Counter`; top-N; stop-words set |
| 2.2 | Group items by key (e.g., names by first letter) | `defaultdict`; sort groups |
| 2.3 | Merge two dicts of inventory counts | Subtract; drop zeros; comprehension version |
| 2.4 | De-duplicate preserving order | Case-insensitive; by key function |
| 2.5 | `BankAccount` class with deposit/withdraw | Custom `InsufficientFunds` exception; transaction history |
| 2.6 | `Rectangle`/`Circle` classes with `area()` | Common base class; `__eq__`, sort by area |
| 2.7 | Read CSV → list of dicts → summary | Bad rows collected; write result to JSON |
| 2.8 | Save/load a list of tasks to JSON | Missing file creates empty list; corrupted JSON handled |
| 2.9 | Safe numeric input parser | Retry loop; range limits; custom error messages |
| 2.10 | Split a script into two modules and import | `if __name__ == "__main__":`; package with `__init__.py` |
| 2.11 | Matrix (list of lists) transpose / row sums | Comprehension-only version |
| 2.12 | Set operations: common/unique tags between two lists | Jaccard similarity |

### Level 3 pool — algorithms, multi-file, testing depth

| # | Drill | Twist ideas for repeats |
|---|---|---|
| 3.1 | Binary search (iterative & recursive) | Find first/last occurrence; tests with `parametrize` |
| 3.2 | `@dataclass` model + sorting by multiple keys | `frozen=True`; `field(default_factory=...)` |
| 3.3 | Generator that yields lines matching a pattern | Chain generators; lazy file reading |
| 3.4 | Recursive directory size with `pathlib` | Skip hidden; top-5 largest files |
| 3.5 | Simple LRU-ish cache with dict | Then compare with `functools.lru_cache` |
| 3.6 | Parse log lines with `re` into dataclasses | Count by level; time window filter |
| 3.7 | pytest fixtures + `tmp_path` for file code | Parametrized error cases |
| 3.8 | Add `logging` instead of `print` to an old drill | Log levels; log to file |

### Ops micro-drills (append to step 1–2 when focus is environments/Git)

| # | Drill |
|---|---|
| O.1 | Show where `python`, `uv`, `git` resolve from (`Get-Command`) and explain each |
| O.2 | Create a branch, commit, switch back, merge, delete branch |
| O.3 | Add then remove a dependency; read the `pyproject.toml`/`uv.lock` diff |
| O.4 | `git log --oneline --graph -n 10`; `git show` a commit; explain it |
| O.5 | Undo: `git restore`, `git restore --staged`, `git commit --amend` (unpushed only) |
| O.6 | Delete `.venv` then rebuild with `uv sync`; prove tests still pass |

## 4. Timing guide

| Budget | Shape |
|---|---|
| 10 min | Steps 1–2 fast (2 min) → one L1/L2 drill without tests (6) → commit + log (2) |
| 15 min | Steps 1–2 (2) → drill + 2 tests (10) → diff/commit/log (3) |
| 20 min | Steps 1–2 (3) → drill + tests (12) → one ops micro-drill (3) → commit/log (2) |

## 5. Review intervals (keep fundamentals in rotation)

| Mastery stage of the drill's skill | Next review |
|---|---|
| Guided | Next session or the one after |
| Independent | ~3–5 days |
| Fluent | ~2–3 weeks (use Variant I) |
| Transferable | ~monthly spot check |

Write the next review date in the log line. If you miss it, just do it next time — **no backlog**.
