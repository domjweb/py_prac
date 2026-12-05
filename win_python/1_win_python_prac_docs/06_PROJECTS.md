# 06 — Applied Engineering Projects

**EPS:** §3C, §7 · **Time per milestone:** ~20 min (Track B) or ~45–65 min (Track A)

Project value is measured by **what was learned and verified**, not polish. Throwaway labs and deliberately broken systems are encouraged.

## How projects work

- Each project is broken into **milestones** small enough to finish in one Track B applied block (≈20 min). Track A sessions can do 2–3 milestones.
- Every milestone ends with a **verification command** and (usually) a commit.
- **Location:** `win_python_practice\projects\applications\<name>\` (multi-session) or `projects\experiments\<name>\` (throwaway). Each project is its **own Git repo** (`git init` inside it); the practice repo ignores `projects\`.
- If a milestone takes three sessions, that's information — note the friction and split it.
- Not every milestone needs to be done before moving on. Skipping stretch milestones is fine.

## Ladder overview

| ID | Project | Lvl | Key skills | Status |
|---|---|---|---|---|
| P0 | Toolchain lab | 1 | Install, PATH, uv, Git, pytest | Not started |
| P1 | `tasks` — task tracker CLI | 1–2 | functions, dicts, JSON, argparse, pytest, Git | Not started |
| P2 | `logscope` — log analyzer | 2–3 | files, re, dataclasses, generators, package layout, ruff, debugger | Not started |
| P3 | Tasks REST API | 4 | FastAPI, pydantic, HTTP, TestClient | — |
| P4 | Persistence | 4 | SQLite, SQLAlchemy, Alembic migrations, config/env vars | — |
| P5 | Containers | 4–5 | Dockerfile, Docker Compose, Postgres container | — |
| P6 | CI | 4 | GitHub Actions: lint + test + build | — |
| P7 | Cloud deploy | 5 | Secrets, logging, deploy, **cleanup checklist** | — |
| P8 | Local Kubernetes | 6 | kind/minikube, Deployment, Service, probes, ConfigMap | — |
| P9 | Polyglot system | 6 | Python + JS/C#/Java services, failure handling, observability | — |

P3–P9 are outlines only; detail them when you reach Level 3–4 (avoid over-planning).

---

## P0 · Toolchain lab
Fully specified in [01_SETUP_TOOLCHAIN.md](01_SETUP_TOOLCHAIN.md).
**Done when:** the success criterion there passes in a fresh terminal.

---

## P1 · `tasks` — task tracker CLI

**Goal:** a command-line to-do tool that stores tasks in a JSON file.
**Location:** `projects\applications\tasks\` — own repo.
**End state:**
```powershell
uv run tasks add "Practice Python" --priority high
uv run tasks list
uv run tasks done 1
uv run tasks list --all
```

| # | Milestone | Verify |
|---|---|---|
| 1.1 | `uv init --package tasks`; `git init`; first commit. Read the generated files and write a 3-line note in the README on what each one is for. | `uv run tasks` prints the template message; `git log` has 1 commit |
| 1.2 | Pure functions in `core.py`: `add_task(tasks, title)`, `complete_task(tasks, id)`, `list_tasks(tasks, show_all)`. Tasks are dicts. **No file I/O yet.** | `uv run pytest` — ≥4 tests pass |
| 1.3 | Storage: `load_tasks(path)` / `save_tasks(tasks, path)` with JSON. Missing file → empty list. | tests with `tmp_path` pass |
| 1.4 | CLI with `argparse` subcommands `add`, `list`, `done`. Wire the console script entry point in `pyproject.toml`. | the 4 commands above work; `uv run tasks --help` |
| 1.5 | Error handling: unknown ID, corrupted JSON, empty title → friendly message + non-zero exit code. | tests for each; `echo $LASTEXITCODE` after a failure is non-zero |
| 1.6 | Feature branch: `git switch -c priority`; add `--priority low/med/high` and sort by it; merge back to `main`. | `git log --oneline --graph` shows the branch + merge |
| 1.7 | Refactor tasks from dicts to a `@dataclass` with `to_dict`/`from_dict`. Tests must keep passing **without editing them** (except imports). | all prior tests green |
| 1.8 *(stretch)* | Due dates with `datetime`; `list --overdue`. | tests with fixed dates |

**Diagnosis add-on (do once after 1.5):** hand-edit `tasks.json` to be invalid JSON; run the CLI; confirm your error handling catches it. Then break it in a way your code *doesn't* handle yet and fix that.

---

## P2 · `logscope` — log analyzer

**Goal:** analyze log files: counts by level, errors per hour, top error messages.
**Location:** `projects\applications\logscope\` — own repo, `src/` layout.

| # | Milestone | Verify |
|---|---|---|
| 2.1 | `uv init --package logscope` (src layout). Write a script that generates a fake `sample.log` (500 lines, mixed levels, a few malformed). | file exists; generator is deterministic (`random.seed`) |
| 2.2 | `LogEntry` dataclass + `parse_line(line) -> LogEntry | None` with `re`. | parametrized tests: valid, malformed, edge whitespace |
| 2.3 | `read_entries(path)` generator; counts by level. | tests; memory stays flat on a big generated file (try 1M lines) |
| 2.4 | CLI: `logscope summary FILE`, `logscope errors FILE --top 5`. | commands run; `--help` |
| 2.5 | Add `ruff`: `uv add --dev ruff`; `uv run ruff check .`; `uv run ruff format .`. Fix all findings. | `ruff check` clean |
| 2.6 | **Debugger milestone:** set a breakpoint in VS Code in `parse_line`, step through one malformed line, inspect variables. Record what you learned in the log. | written log line |
| 2.7 | Logging: replace prints with `logging`; `--verbose` flag. | `-v` shows debug lines; default doesn't |
| 2.8 | **Conflict lab:** two branches edit the same function differently; merge; resolve the conflict by hand. | `git log --graph` shows merge; tests green |
| 2.9 *(stretch)* | `errors-per-hour` histogram printed as text bars. | test on fixture data |

---

## P3–P9 outlines (expand later)

- **P3 Tasks REST API:** FastAPI app exposing P1's core logic: `GET/POST /tasks`, `PATCH /tasks/{id}`. Pydantic models, validation errors, `TestClient` tests, `Invoke-RestMethod` manual checks, OpenAPI docs at `/docs`.
- **P4 Persistence:** swap JSON for SQLite via SQLAlchemy; Alembic migration adds a column; DB URL from env var; tests use a temp DB.
- **P5 Containers:** Dockerfile (slim image, non-root, uv), `docker compose` with API + Postgres; healthcheck; break the network on purpose and diagnose.
- **P6 CI:** GitHub Actions workflow — `uv sync`, `ruff check`, `pytest`, build image. Make it fail on purpose, read the logs, fix.
- **P7 Cloud deploy:** one small deploy (provider TBD) with **spending alert set first**, secrets from the platform (never in Git), logs inspected, and a written cleanup checklist executed.
- **P8 Local Kubernetes:** kind or minikube; Deployment + Service + ConfigMap + liveness/readiness probes; `kubectl describe/logs` troubleshooting of a deliberately broken manifest.
- **P9 Polyglot:** Python API + a service in JS/C#/Java; timeouts/retries between them; structured logs; one design doc of tradeoffs.

## Safety & cleanup (EPS §6)

- Git destructive practice (reset, rebase, force) only in disposable repos under `scratch\` or `projects\experiments\`.
- Before `Remove-Item -Recurse -Force`, run `Get-ChildItem <path>` and read the path twice.
- No real secrets/credentials in any project. Use `.env` files listed in `.gitignore`, with fake values.
- Cloud (P7+): spending alert + least-privilege account **before** creating anything; cleanup checklist at session end.
