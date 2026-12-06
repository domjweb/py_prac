# Python Track — Engineering Practice System (macOS)

**Inherits:** Engineering Practice System (EPS) v1.0 (master template not stored in this repo)
**Platform:** macOS · zsh
**Created:** 2026-12-06 (adapted from `win_python`)

> Repetition builds fluency. Variation builds adaptability. Projects build engineering judgment.

This folder is the Python-specific layer of the EPS on the Mac. The master plan defines *how* practice works; these files define *what* to practice in Python, *in which order*, and *how to prove it*. The Windows twin lives in `win_python/`; the two tracks are independent (separate logs, separate practice projects).

## Current status

| Field | Value |
|---|---|
| Self-reported level | Beginner / rusty |
| Assessed level | _Not yet assessed — run [02_ASSESSMENT.md](02_ASSESSMENT.md)_ |
| Toolchain | _Not verified — `brew`, `uv` not installed as of 2026-12-06 (git present)_ |
| Current focus-cycle step | 1 — Fundamentals (see [07_SESSION_MENU.md](07_SESSION_MENU.md)) |
| Active project | P0 — Toolchain lab (see [06_PROJECTS.md](06_PROJECTS.md)) |

Update this table when something changes. Detailed tracking lives in [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md).

## The files

| File | Use it for | EPS section |
|---|---|---|
| [01_SETUP_TOOLCHAIN.md](01_SETUP_TOOLCHAIN.md) | Install and verify Homebrew, uv, Python, Git; create the practice project | §12 milestone 1 |
| [01a_BASICS_WALKTHROUGH.md](01a_BASICS_WALKTHROUGH.md) | Do every basic once (comments → data structures → classes) before being assessed | §3A |
| [02_ASSESSMENT.md](02_ASSESSMENT.md) | Practical diagnostic that sets your starting level per skill | §10 |
| [03_PROGRESSION_LADDER.md](03_PROGRESSION_LADDER.md) | Python Levels 1–6 and what "mastered" means | §4, §5 |
| [04_ROUTINES.md](04_ROUTINES.md) | The fixed warm-up sequence + rotating drill content | §3A |
| [05_CHALLENGES.md](05_CHALLENGES.md) | Unfamiliar challenges with tests and withheld hints | §3B |
| [06_PROJECTS.md](06_PROJECTS.md) | Applied engineering project ladder | §3C, §7 |
| [07_SESSION_MENU.md](07_SESSION_MENU.md) | Pick today's session (A / B / Recovery / Rest) and its timing | §2, §9 |
| [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md) | Skill tracker + session logs | §9, §10 |

## Start a session in 3 steps

1. **Pick the session** — open [07_SESSION_MENU.md](07_SESSION_MENU.md), answer the two questions (time, energy), pick A, B, Recovery, or Rest.
2. **Run it** — warm-up from [04_ROUTINES.md](04_ROUTINES.md) → one challenge from [05_CHALLENGES.md](05_CHALLENGES.md) → next milestone in [06_PROJECTS.md](06_PROJECTS.md).
3. **Close it** — verify (tests/commands), review the diff, commit if useful, add a log entry in [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md).

**First session ever on the Mac?** Do [01_SETUP_TOOLCHAIN.md](01_SETUP_TOOLCHAIN.md), then work through [01a_BASICS_WALKTHROUGH.md](01a_BASICS_WALKTHROUGH.md) over a few sessions, then as much of [02_ASSESSMENT.md](02_ASSESSMENT.md) as time allows.

## Where code lives

Everything is inside one Git repo, `~/Repos/py_prac`, outside iCloud-synced folders. GitHub is the backup.

```text
~/Repos/py_prac/
├── win_python/                      ← Windows track (hidden on this Mac via sparse checkout, later)
└── mac_python/
    ├── 1_mac_python_prac_docs/      ← these files (plans, catalogs, logs)
    ├── 2_mac_python_notes/          ← your own study notes / flashcard source
    ├── 3_mac_python_practice/       ← one uv project for daily practice
    │   ├── pyproject.toml
    │   ├── routines/                ← warm-up drills, one folder per topic
    │   ├── challenges/              ← PY-C-### attempts, one folder per challenge
    │   ├── basics/                  ← 01a walkthrough files
    │   ├── scratch/                 ← disposable experiments (git-ignored)
    │   └── projects/                ← git-ignored; each real project is its own repo
    └── 4_mac_python_training/       ← course material (separate, untouched by EPS)
```

Why `projects/` is ignored: each real project gets its **own** Git repository (EPS §8). Nesting repos inside a tracked folder causes confusion.

## Working on both machines

- **Pull before you start, push when you finish.** `git pull` first thing, `git add` / `git commit` / `git push` at the end of the session.
- Each machine only edits its own folder (`mac_python/` vs `win_python/`), so merge conflicts should not happen. The shared files are the root `.gitignore` (and `.gitattributes`); edit those rarely.

## Ground rules (from the EPS)

- Work first. A missed session creates **no backlog**. Never double the next session.
- Fixed steps, rotating content. Don't memorize answers — memorize the workflow.
- Attempt from memory first; hints second; full solutions only when you ask.
- Evidence over notes: code, passing tests, commits, diagnosed failures.
- No real secrets, credentials, employer code, or production data in practice repos or AI prompts.
