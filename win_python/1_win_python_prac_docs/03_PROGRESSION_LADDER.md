# 03 — Python Progression Ladder

**EPS:** §4 (progression), §5 (language tracks)

Levels are **guides, not prerequisites**. Progress independently per skill. Operational skills (Git, environments, testing) start at Level 1 — they don't wait for advanced Python.

## Levels at a glance

| Lvl | Python language | Tooling & operations | Frameworks / apps | Typical project |
|---|---|---|---|---|
| 1 | Syntax, types, f-strings, `if`, `for`/`while`, functions, `print`/`input`, reading tracebacks | PowerShell navigation, `python --version`, `uv run`, `git status/add/commit/log` | — | P0 Toolchain lab |
| 2 | Lists, dicts, sets, tuples, comprehensions, modules/imports, classes, exceptions, `pathlib`, JSON | `uv init/add/remove`, `pyproject.toml`, `uv.lock`, `.venv`, branches, `git diff/restore` | `argparse` | P1 Task tracker CLI |
| 3 | Multi-file packages, dataclasses, type hints, generators, sorting/searching, recursion, logging, `datetime` | pytest (fixtures, parametrize), VS Code debugger, `ruff`, merge conflicts, `.gitignore` | `requests`/`httpx` (consume an API) | P2 Log analyzer |
| 4 | HTTP concepts, pydantic models, SQL basics, context managers, decorators | GitHub Actions CI, Dockerfile, env vars & config, ports/localhost, `curl`/`Invoke-RestMethod` | **FastAPI**, SQLite, SQLAlchemy, Alembic | P3 REST API, P4 Persistence, P6 CI |
| 5 | `async`/`await`, concurrency (`asyncio`, threads vs processes), input validation & security basics, robust error handling | Docker Compose, structured logging, secrets handling, cloud basics, deployment | FastAPI + Postgres, optional **Django** | P5 Containers, P7 Cloud |
| 6 | Architecture (layers, ports/adapters), profiling & performance, distributed design | Kubernetes, IaC, reliability (health checks, retries, timeouts), advanced CI/CD | Multi-service / polyglot | P8 Kubernetes, P9 Polyglot |

## Level 1–3 detail (where you'll spend the next months)

### Level 1 — Foundations
- **Language:** `int/float/str/bool/None`, arithmetic & integer division/modulo, string methods (`split`, `strip`, `lower`, `join`, `replace`), f-string formatting (`:.2f`, `:>8`), `if/elif/else`, `for` with `range`/`enumerate`, `while` + `break/continue`, functions with params/defaults/return, scope basics.
- **Debug:** read a traceback bottom-up; `print`-debugging; common errors: `NameError`, `TypeError`, `IndexError`, `KeyError`, `ValueError`, `IndentationError`.
- **Ops:** `Set-Location`, `Get-ChildItem -Force`, `Get-Location`, `New-Item`, `Remove-Item`; tool versions; `uv run python file.py`; status → add → commit → log.
- **Evidence of done:** can write a 20-line script from a blank file without lookups; can explain any traceback in plain words.

### Level 2 — Data & structure
- **Language:** list/dict/set/tuple operations; comprehensions; unpacking; `sorted(key=...)`; modules and `import`; `if __name__ == "__main__":`; classes (`__init__`, methods, `__repr__`, `__eq__`); raising and catching exceptions; custom exception class; `pathlib`, `with open(...)`, `json`, `csv`.
- **Ops:** `uv init/add/remove/sync`, what `.venv` is, `pyproject.toml` vs `uv.lock`; Git branches (`switch -c`, `merge`), `diff`, `restore`, `.gitignore`; write and run a pytest test.
- **Evidence of done:** builds a small multi-function CLI that reads/writes a JSON file, with tests, in one session.

### Level 3 — Programs, not scripts
- **Language:** packages (`src/` layout), `dataclasses`, type hints (+ reading them), generators/iterators, recursion, basic algorithms (binary search, sorting with keys, counting, two-pointer), `logging`, `datetime`, `re` basics.
- **Ops:** pytest fixtures/parametrize/`tmp_path`, VS Code breakpoints & stepping, `ruff check`/`ruff format`, resolving a merge conflict, reading another person's code.
- **Evidence of done:** a multi-file app with a test suite that you can debug with breakpoints; resolves a conflict without guidance.

### Levels 4–6
Expand these when Level 3 is mostly **Independent**. Ask for "a detailed Level 4 breakdown for the Python track" at that time, rather than planning now (EPS §12.8: refine from observed friction, don't over-plan).

---

## Mastery stages (per skill)

| Stage | Definition | Evidence required to claim it |
|---|---|---|
| **Guided** | Completed with instructions or references | One completion |
| **Independent** | Completed without step-by-step help | 2+ completions from memory on *different* content, tests pass |
| **Fluent** | Reliable, efficient, can explain choices | 3+ independent completions spread over ≥2 weeks, including one **delayed recall** (≥7 days later), plus you explained the approach aloud or in a log line |
| **Transferable** | Applied to unfamiliar code, task, or platform | Used the skill in an unseen challenge, someone else's codebase, or another OS (macOS/WSL) |

**Advancement checklist** (EPS §4): independent execution ✔ passing verification ✔ explanation of approach ✔ diagnosis of a failure ✔ later recall ✔.

Mastered skills move to a **longer review interval**, never retired (see [04_ROUTINES.md](04_ROUTINES.md) §5).

## When to increase difficulty

Raise the level of a skill only when the **core actions are reliable** — i.e., the routine's steps no longer cause friction and the last 2–3 attempts were Independent. If a harder challenge collapses to Guided twice in a row, step back one level for that skill; that's calibration, not regression.
