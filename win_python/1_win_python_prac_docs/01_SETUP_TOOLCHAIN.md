# 01 — Toolchain Setup & Verification

**EPS:** §12 milestone 1 · **Project:** P0 (Toolchain lab) · **Shell:** Windows PowerShell 5.1
**Time:** one Track B session (≈60 min), sometimes two. This *is* the applied lab for your first session.

> PowerShell 5.1 reminder: no `&&` / `||`. Use `;` to chain, or `cmd1; if ($?) { cmd2 }`.

## Success criterion (define before you start)

> In a **new** PowerShell window: `python --version`, `uv --version`, and `git --version` all print versions; `win_python_practice` is a Git repo with one commit; `uv run pytest` passes one test.

---

## 1. Inspect before installing

Always look before you change anything.

```powershell
$PSVersionTable.PSVersion
winget --version
Get-Command python, py, uv, git -ErrorAction SilentlyContinue | Select-Object Name, Source
```

Record what was found. Nothing found = expected on 2026-11-20.

## 2. Turn off the Microsoft Store `python` alias

If `python` prints *"Python was not found; run without arguments to install from the Microsoft Store"*, that's the Store alias, not a real Python.

**Settings → Apps → Advanced app settings → App execution aliases** → turn **off** `python.exe` and `python3.exe` (App Installer).

## 3. Install the tools (winget)

**Version policy:** use the newest Python release that has been out for at least ~6 months. As of 2026-11 that's **3.14**. A brand-new release (e.g. 3.15) is optional, because some packages may not support it yet.

### 3a. Python — look first

```powershell
winget search Python.Python
```

Read the list before installing. Then pick **one** of the two routes below and note which one you used in the progress log.

**Route 1: classic python.org installer** (if `Python.Python.3.14` is listed)

```powershell
# The override flags apply to the classic installer only: they add python to PATH and install the py launcher.
winget install --id Python.Python.3.14 -e --override "/quiet InstallAllUsers=0 PrependPath=1 Include_launcher=1"
```

**Route 2: Python install manager** (if `Python.PythonInstallManager` is listed; this is the newer route python.org recommends)

```powershell
winget install --id Python.PythonInstallManager -e
# new terminal
py install 3.14
py list
```

If the install manager prompts about PATH or aliases, accept the defaults and read what it says. Then check with step 4.

### 3b. uv and Git

```powershell
# uv: project/env/dependency manager (also can install Python versions)
winget install --id astral-sh.uv -e

# Git
winget install --id Git.Git -e
```

- **Close every terminal and VS Code completely**, then reopen. PATH changes only apply to new processes.

## 4. Verify

```powershell
python --version
py --list          # Route 2 (install manager): py list
uv --version
git --version
(Get-Command python).Source
python -c "import sys; print(sys.executable)"
```

✅ All print without error. `python` resolves to a path under `AppData\Local\Programs\Python\...` (not `WindowsApps`).

### Git identity (one-time)

```powershell
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
git config --global core.autocrlf true
git config --global --list
```

Use whatever name/email you use for GitHub. Never put credentials in a practice repo.

### Optional editor setup

- VS Code extensions: **Python** (Microsoft), **Pylance**. Later: **Ruff**.
- In VS Code: `Ctrl+Shift+P` → *Python: Select Interpreter* → choose the project's `.venv` once one exists.

## 5. Create the practice workspace

```powershell
Set-Location "$HOME\Repos\win_python\win_python_practice"
Get-Location
Get-ChildItem -Force

uv init --name python-practice --no-workspace .
uv add --dev pytest
New-Item -ItemType Directory routines, challenges, scratch, projects\experiments, projects\applications
```

Create `.gitignore` (append to the one `uv init` made, if present):

```powershell
Add-Content .gitignore -Encoding utf8 -Value "`n# EPS practice layout`nscratch/`nprojects/`n.pytest_cache/`n__pycache__/`n.venv/"
Get-Content .gitignore
```

First test (proves Python + uv + pytest work together):

```powershell
New-Item -ItemType Directory routines\smoke
Set-Content routines\smoke\test_smoke.py -Encoding utf8 -Value "def test_math():`n    assert 2 + 2 == 4"
uv run pytest -q
```

✅ `1 passed`.

First commit. (`uv init` usually creates the Git repo for you when the folder isn't already inside one. Running `git init` again is harmless. Check with `Test-Path .git`.)

```powershell
Test-Path .git
git init
git status
git add .
git status
git commit -m "Set up Python practice workspace"
git log --oneline
```

✅ One commit shown. `scratch\` and `projects\` do not appear in `git status`.

## 6. Close the session

- Run the success criterion check in a **brand-new** terminal.
- Log it in [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md): versions installed, anything that broke, how you fixed it.
- Update the status table in [README.md](README.md).

---

## Troubleshooting

| Symptom | Likely cause | What to check / try |
|---|---|---|
| "Python was not found… Microsoft Store" | Store alias still on | Step 2. Then new terminal. |
| `python` not recognized but `py` works | PATH not updated | New terminal; check `$env:Path -split ';'` for `Python314`. Use `py -3.14` meanwhile. Re-run installer → *Modify* → *Add to PATH*. |
| `uv`/`git` not recognized after install | Old terminal / VS Code still running | Fully close VS Code (all windows), reopen. |
| `uv run` uses a different Python than expected | uv picked another interpreter | `uv run python -c "import sys; print(sys.executable)"`; `uv python list`; pin with `uv python pin 3.14`. |
| `pytest` not found | Ran bare `pytest` instead of via uv | Use `uv run pytest`. |
| Script execution disabled (`.ps1` won't run) | PowerShell execution policy | `Get-ExecutionPolicy -List`; if needed: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. |
| File-lock errors, slow `.venv`, or "conflicted copy" files | Project is inside OneDrive (or another synced folder) | Check with `Get-Location`. Dev work belongs in `$HOME\Repos`, outside OneDrive. Move it there, then delete and rebuild `.venv` with `uv sync` (a venv stores absolute paths and breaks when moved). |
| CRLF/LF warnings in Git | Line-ending conversion | Harmless with `core.autocrlf true`. |

## Repeat this later as a drill

Toolchain setup is not a one-time event. Later setup-from-scratch drills ([04_ROUTINES.md](04_ROUTINES.md), Variant S) rebuild a project in `scratch\` from nothing.

Full fresh-machine practice lives in the shared **[Environments Lab](../../win_practice/environments/README.md)**:
- **E-02:** this whole page, repeated on a clean Windows VM snapshot.
- **E-03:** deliberately broken PATH scenarios.
- **E-01:** the WSL/Linux version of this page.
- **E-06:** turning this page into a `bootstrap.ps1` script.

Doing this page on macOS (zsh) is the **Transferable**-stage check.
