# Python Track — Engineering Practice System

**Inherits:** [Engineering Practice System (EPS) v1.0](../../ENGINEERING_PRACTICE_SYSTEM_TEMPLATE.md)
**Platform:** Windows 11 · PowerShell 5.1 (WSL later, optional)
**Created:** 2026-11-20

> Repetition builds fluency. Variation builds adaptability. Projects build engineering judgment.

This folder is the Python-specific layer of the EPS. The master plan defines *how* practice works; these files define *what* to practice in Python, *in which order*, and *how to prove it*.

## Current status

| Field | Value |
|---|---|
| Self-reported level | Beginner / rusty |
| Assessed level | _Not yet assessed — run [02_ASSESSMENT.md](02_ASSESSMENT.md)_ |
| Toolchain | _Not verified — Python, uv, Git not on PATH as of 2026-11-20_ |
| Current focus-cycle step | 1 — Fundamentals (see [07_SESSION_MENU.md](07_SESSION_MENU.md)) |
| Active project | P0 — Toolchain lab (see [06_PROJECTS.md](06_PROJECTS.md)) |

Update this table when something changes. Detailed tracking lives in [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md).

## The files

| File | Use it for | EPS section |
|---|---|---|
| [01_SETUP_TOOLCHAIN.md](01_SETUP_TOOLCHAIN.md) | Install and verify Python, uv, Git; create the practice workspace | §12 milestone 1 |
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

**First session ever?** Do [01_SETUP_TOOLCHAIN.md](01_SETUP_TOOLCHAIN.md) (that *is* the applied lab), then work through [01a_BASICS_WALKTHROUGH.md](01a_BASICS_WALKTHROUGH.md) over a few sessions, then as much of [02_ASSESSMENT.md](02_ASSESSMENT.md) as time allows. Finishing the assessment can span two sessions — that's fine.

## Where code lives

Docs stay here in `win_python_docs\`. Code goes in `win_python_practice\`. The practice subfolders below are created during setup ([01_SETUP_TOOLCHAIN.md](01_SETUP_TOOLCHAIN.md) §5), not in advance.

Everything lives under `C:\Users\domin\Repos\` (`$HOME\Repos`), **outside OneDrive**. Sync tools and Git don't mix well: OneDrive tries to sync thousands of `.venv` and `.git` files, locks them mid-write, and can create conflicted copies. Keep all dev work out of synced folders. GitHub is the backup.

```text
$HOME\Repos\
├── ENGINEERING_PRACTICE_SYSTEM_TEMPLATE.md
├── win_practice\                ← shared labs (environments, later Git/Docker…)
└── win_python\
    ├── win_python_docs\         ← these files (plans, catalogs, logs)
    ├── win_python_notes\        ← your own study notes / flashcard source
    ├── win_python_practice\     ← one Git repo + one uv project for daily practice
    │   ├── pyproject.toml
    │   ├── routines\            ← warm-up drills, one folder per topic
    │   ├── challenges\          ← PY-C-### attempts, one folder per challenge
    │   ├── scratch\             ← disposable experiments (git-ignored)
    │   └── projects\            ← git-ignored by the practice repo
    │       ├── experiments\     ← throwaway labs, each its own repo if needed
    │       └── applications\    ← multi-session builds, each its own repo
    └── win_python_training\     ← course material (separate, untouched by EPS)
```

Why projects are ignored by the practice repo: each real project gets its **own** Git repository (EPS §8). Nesting repos inside a tracked folder causes confusion; ignoring `projects\` avoids that.

## Ground rules (from the EPS)

- Work first. A missed session creates **no backlog**. Never double the next session.
- Fixed steps, rotating content. Don't memorize answers — memorize the workflow.
- Attempt from memory first; hints second; full solutions only when you ask.
- Evidence over notes: code, passing tests, commits, diagnosed failures.
- No real secrets, credentials, employer code, or production data in practice repos or AI prompts.
