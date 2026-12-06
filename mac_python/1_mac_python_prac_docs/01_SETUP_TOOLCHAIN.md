# 01 — Toolchain Setup & Verification (macOS)

**EPS:** §12 milestone 1 · **Project:** P0 (Toolchain lab) · **Shell:** zsh (Terminal or VS Code terminal)
**Time:** one Track B session (≈45–60 min). This *is* the applied lab for your first Mac session.

> zsh chains commands with `&&` (run the next only if the previous succeeded) and `;` (always run the next). Unlike PowerShell 5.1, `&&` works here.

## Success criterion (define before you start)

> In a **new** Terminal window: `python --version` (via uv), `uv --version`, and `git --version` all print versions; `3_mac_python_practice` is a working uv project inside the `py_prac` Git repo; `uv run pytest` passes one test.

---

## 1. Inspect before installing

Always look before you change anything.

```zsh
echo $SHELL
sw_vers -productVersion
uname -m                       # arm64 = Apple Silicon
for c in brew git uv python3 code gh; do printf "%s: " $c; command -v $c || echo "not found"; done
```

State on 2026-12-06: `brew`, `uv`, `code`, `gh` not found. `git` and `python3` are Apple's (`/usr/bin/...`, part of the Xcode Command Line Tools).

> `/usr/bin/python3` is Apple's own Python. **Don't build on it.** We let `uv` install and manage Python instead (§3).

## 2. Install Homebrew (the Mac package manager; equivalent of winget)

Homebrew's installer is a script you download and run. Get the exact current command from **https://brew.sh** (copy it from there, don't trust a copy in a note), paste it in Terminal, and read what it says before it asks for your password.

When it finishes it prints a **"Next steps"** block that adds brew to your PATH. On Apple Silicon that's:

```zsh
echo >> ~/.zprofile
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
eval "$(/opt/homebrew/bin/brew shellenv)"
```

Use the lines Homebrew actually prints if they differ. Then verify:

```zsh
brew --version
brew doctor
```

## 3. Install the tools

```zsh
# uv: project/env/dependency manager; also installs Python versions
brew install uv

# Python itself, managed by uv (version policy: newest release at least ~6 months old; 3.14 as of 2026-12)
uv python install 3.14
uv python list --only-installed

# Optional but useful
brew install gh                          # GitHub CLI (auth, PRs)
brew install --cask visual-studio-code   # editor
```

Git is already present (Apple Git). Installing a newer one with `brew install git` is optional.

**Close Terminal and VS Code completely and reopen.** PATH changes only apply to new processes.

## 4. Verify

```zsh
uv --version
git --version
uv run --python 3.14 python --version
uv run --python 3.14 python -c "import sys; print(sys.executable)"
which -a git uv
```

✅ All print without error. `uv` resolves to `/opt/homebrew/bin/uv`.

### Git identity (one-time) — already done on this Mac

```zsh
git config --global --list | grep -E 'user\.|autocrlf|defaultBranch'
```

Expected: `user.name`, `user.email`. Then set these two (macOS uses LF line endings, so `input`, not `true`):

```zsh
git config --global init.defaultBranch main
git config --global core.autocrlf input
```

Never put credentials in a practice repo.

### GitHub auth (needed to push)

```zsh
gh auth login          # GitHub.com → HTTPS → authenticate via browser
gh auth status
```

### Optional editor setup

- VS Code extensions: **Python** (Microsoft), **Pylance**. Later: **Ruff**.
- `Cmd+Shift+P` → *Shell Command: Install 'code' command in PATH* (so `code .` works in Terminal).
- `Cmd+Shift+P` → *Python: Select Interpreter* → choose the project's `.venv` once one exists.

## 5. Create the practice project

The Git repo already exists (`~/Repos/py_prac`), so this project lives **inside it**. Don't `git init` again.

```zsh
cd ~/Repos/py_prac/mac_python/3_mac_python_practice
pwd
ls -la

uv init --name python-practice --no-workspace --package .
uv add --dev pytest
mkdir -p routines challenges scratch projects/experiments projects/applications
```

- `--package` gives the `src/python_practice/` layout (same as the Windows project). Check what `uv init` created: `ls -la` and `cat pyproject.toml`.
- If `uv init` complains that a `README.md` or `.git` is involved, read the message; it doesn't need `git init` since you're already in a repo.

Create the project's own `.gitignore` (the repo root one already covers `.venv`, `__pycache__`, etc.):

```zsh
cat >> .gitignore <<'GI'

# EPS practice layout
scratch/
projects/experiments/
projects/applications/
.DS_Store
GI
cat .gitignore
```

First test (proves Python + uv + pytest work together):

```zsh
mkdir -p routines/smoke
cat > routines/smoke/test_smoke.py <<'PY'
def test_math():
    assert 2 + 2 == 4
PY
uv run pytest -q
```

✅ `1 passed`.

First commit:

```zsh
cd ~/Repos/py_prac
git status
git add mac_python
git status
git commit -m "Set up Mac Python practice workspace"
git log --oneline | head -3
```

✅ One new commit. `scratch/` and `projects/` do not appear in `git status`. Then `git push`.

## 6. Close the session

- Run the success criterion check in a **brand-new** terminal.
- Log it in [08_PROGRESS_LOG.md](08_PROGRESS_LOG.md): versions installed, anything that broke, how you fixed it.
- Update the status table in [README.md](README.md).

---

## Troubleshooting

| Symptom | Likely cause | What to check / try |
|---|---|---|
| `brew: command not found` after install | PATH step skipped | Re-run the `eval "$(/opt/homebrew/bin/brew shellenv)"` lines from §2; open a new terminal. |
| `uv: command not found` after `brew install` | Old terminal | Fully quit Terminal/VS Code, reopen. `which -a uv`. |
| `python` not found | macOS has no bare `python` | Use `uv run python ...` (project) or `python3` (Apple's, avoid). |
| `uv run` uses a different Python than expected | uv picked another interpreter | `uv run python -c "import sys; print(sys.executable)"`; `uv python list`; pin with `uv python pin 3.14`. |
| `pytest` not found | Ran bare `pytest` | Use `uv run pytest`. |
| `externally-managed-environment` from pip | Homebrew/Apple Python protects itself | Intended. Use `uv add` / `uv pip` inside a project, not system `pip`. |
| `xcrun: error: invalid active developer path` | Command Line Tools missing/outdated | `xcode-select --install`. |
| `.DS_Store` shows in `git status` | Finder metadata | Add `.DS_Store` to `.gitignore`; `git rm --cached` it if already tracked. |
| `permission denied` running a script | Missing execute bit | `chmod +x script.sh`, or run `zsh script.sh`. |
| Sync-tool conflicts / slow `.venv` | Repo inside iCloud Drive/Dropbox | `~/Repos` is outside iCloud; keep it that way. Desktop/Documents may sync if iCloud Desktop & Documents is on. |

## Repeat this later as a drill

Toolchain setup is not a one-time event. Later setup-from-scratch drills ([04_ROUTINES.md](04_ROUTINES.md), Variant S) rebuild a project in `scratch/` from nothing.

Having now done this on both Windows and macOS, the **Transferable**-stage check for toolchain setup is met once you can explain what each Windows step maps to here (winget → brew, PowerShell → zsh, App execution aliases → n/a, `py` launcher → `uv python`).
